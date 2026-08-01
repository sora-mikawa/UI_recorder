import time, json, pyautogui

def play(events_path):
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0   # ← ここで待ち時間をゼロにする
    with open(events_path, "r", encoding="utf-8") as f:
        events = json.load(f)

    start_time = time.time()
    key_map = {"Key.enter":"enter","Key.space":"space","Key.esc":"esc",
               "Key.up":"up","Key.down":"down","Key.left":"left","Key.right":"right"}

    for event in events:
        time.sleep(max(0, event["time"] - (time.time()-start_time)))
        if event["type"] == "mouse_click":
            x,y = event["x"], event["y"]
            btn = "left" if "left" in event["button"] else "right"
            if event["pressed"]: pyautogui.mouseDown(x,y,button=btn)
            else: pyautogui.mouseUp(x,y,button=btn)

        elif event["type"] in ("mouse_move","mouse_drag"):
            pyautogui.moveTo(event["x"], event["y"], duration=0)

        elif event["type"] in ("key_press","key_release"):
            key = event["key"]
            if key.startswith("'") and key.endswith("'"):
                char = key.strip("'")
                if event["type"]=="key_press": pyautogui.keyDown(char)
                else: pyautogui.keyUp(char)
            elif key in key_map:
                k = key_map[key]
                if event["type"]=="key_press": pyautogui.keyDown(k)
                else: pyautogui.keyUp(k)
