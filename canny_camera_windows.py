"""Windows 내장 카메라로 실시간 Canny 윤곽선을 표시합니다."""

import time

import cv2


CAMERA_INDEX = 0
WINDOW = "Canny Camera | Space: Original / Edges | Q or Esc: Exit"
BACKENDS = (("Media Foundation", cv2.CAP_MSMF), ("DirectShow", cv2.CAP_DSHOW))


def read_frame(cap, attempts=3):
    """카메라 초기화 중이거나 일시적으로 비어 있는 프레임은 건너뜁니다."""
    for _ in range(attempts):
        ok, frame = cap.read()
        if ok and frame is not None and frame.size:
            return frame
        time.sleep(0.05)
    return None


def canny_edges(frame):
    gray = frame if frame.ndim == 2 else cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 1.5)
    return cv2.Canny(blurred, 50, 150)


def main():
    for name, backend in BACKENDS:
        print(f"[{name}] 카메라 {CAMERA_INDEX}번 연결 시도 중...", flush=True)
        cap = None
        stage = "카메라 열기"
        try:
            cap = cv2.VideoCapture(CAMERA_INDEX, backend)
            if not cap.isOpened():
                print(f"[{name}] 카메라를 열 수 없습니다.")
                continue

            stage = "첫 프레임 수신"
            frame = read_frame(cap, attempts=12)
            if frame is None:
                print(f"[{name}] 카메라가 열렸지만 첫 프레임을 받지 못했습니다.")
                continue

            height, width = frame.shape[:2]
            print(f"[{name}] 영상 수신 성공 ({width} x {height})")
            print("영상 창에서 스페이스바로 원본과 윤곽선을 전환하고 Q 또는 Esc로 종료하세요.")
            show_original = False
            while frame is not None:
                stage = "영상 처리 및 표시"
                cv2.imshow(WINDOW, frame if show_original else canny_edges(frame))
                key = cv2.waitKey(1) & 0xFF
                if key in (27, ord("q"), ord("Q")) or cv2.getWindowProperty(
                    WINDOW, cv2.WND_PROP_VISIBLE
                ) < 1:
                    return 0
                if key == ord(" "):
                    show_original = not show_original
                stage = "영상 수신"
                frame = read_frame(cap)
            print(f"[{name}] 영상 수신이 중단되었습니다.")
        except cv2.error as error:
            print(f"[{name}] {stage} 오류: {error}")
            if stage == "영상 처리 및 표시":
                return 1
        finally:
            if cap is not None:
                cap.release()
            cv2.destroyAllWindows()

    print("두 방식 모두 영상 연결에 실패했습니다.")
    print("Windows 설정 > 개인 정보 및 보안 > 카메라에서 데스크톱 앱의 접근을 확인하세요.")
    print("카메라를 사용하는 다른 앱을 닫고 내장 카메라 차단 기능이 켜져 있는지 확인하세요.")
    return 1


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        pass
