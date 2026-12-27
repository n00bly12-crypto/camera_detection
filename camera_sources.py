"""Select a DirectShow camera by its Windows name, keeping the original index."""
import re
import sys


def camera_kind(name):
    text = name.casefold()
    if re.search(r"virtual|\bobs\b|manycam|snap camera|ndi video|screen capture|"
                 r"\bir\b|infrared|windows hello|가상|적외선", text):
        return "ignore"
    if re.search(r"ov02c10|integrated|built[ -]?in|internal|front[ -]?facing|"
                 r"camera sensor|laptop|내장|전면", text):
        return "laptop"
    if re.search(r"brio|logitech|\blogi\b|external|usb (?:2\.0 |3\.0 )?(?:web)?cam|"
                 r"\bc9[0-9]{2}[a-z]*\b|외장", text):
        return "external"
    return "unknown"


def devices():
    try:
        from pygrabber.dshow_graph import FilterGraph
        return FilterGraph().get_input_devices()
    except ImportError as exc:
        raise SystemExit("Camera selection requires pygrabber. Run SETUP_WINDOWS.cmd.") from exc
    except Exception as exc:
        raise SystemExit(f"Could not list Windows cameras: {exc}") from exc


def select_camera(role, names=None):
    if role not in ("laptop", "external"):
        raise ValueError(role)
    names = devices() if names is None else names
    choices = [i for i, name in enumerate(names) if camera_kind(name) == role]
    if role == "external":
        brio = [i for i in choices if "brio" in names[i].casefold()]
        choices = brio or choices
    if len(choices) == 1:
        index = choices[0]
    else:
        options = choices or [i for i, name in enumerate(names) if camera_kind(name) == "unknown"]
        if not options:
            print("Windows devices:", ", ".join(names) or "none")
            raise SystemExit(f"No {role} camera found. Connect or enable it and relaunch.")
        print(f"Choose the {role} camera for this session:")
        for i in options:
            print(f"  {i} - {names[i]}")
        answer = input("Camera number (Enter cancels): ").strip()
        if answer not in {str(i) for i in options}:
            raise SystemExit("No camera selected.")
        index = int(answer)
    print(f"Selected {role} camera {index}: {names[index]}", flush=True)
    return index


def classic_canny(role):
    import canny_camera_windows as canny
    canny.CAMERA_INDEX = select_camera(role)
    # Other Windows backends may enumerate the same devices in another order.
    canny.BACKENDS = (("DirectShow", canny.cv2.CAP_DSHOW),)
    return canny.main()


if __name__ == "__main__":
    if sys.argv[1:] == ["list"]:
        names = devices()
        for i, name in enumerate(names):
            print(f"{i}  {name}  [{camera_kind(name)}]")
        if not names:
            print("No camera devices found.")
    else:
        raise SystemExit(classic_canny(sys.argv[1]))
