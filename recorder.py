import time, json, os, pyautogui
from pynput import mouse, keyboard

def record(save_dir):
    events = []
    start_time = time.time()
    pressed_buttons = set()
    screenshot_path = os.path.join(save_dir, "screenshot_start.png")
    pyautogui.screenshot(screenshot_path)

    def on_move(x, y):
        if pressed_buttons:
            events.append({"type":"mouse_drag","x":x,"y":y,
                           "buttons":[str(b) for b in pressed_buttons],
                           "time":time.time()-start_time})
        else:
            events.append({"type":"mouse_move","x":x,"y":y,
                           "time":time.time()-start_time})

    def on_click(x, y, button, pressed):
        if pressed: pressed_buttons.add(button)
        else: pressed_buttons.discard(button)
        events.append({"type":"mouse_click","x":x,"y":y,
                       "button":str(button),"pressed":pressed,
                       "time":time.time()-start_time})

    def on_press(key):
        events.append({"type":"key_press","key":str(key),
                       "time":time.time()-start_time})

    def on_release(key):
        events.append({"type":"key_release","key":str(key),
                       "time":time.time()-start_time})
        if key == keyboard.Key.esc:
            return False

    with mouse.Listener(on_click=on_click, on_move=on_move) as ml, \
         keyboard.Listener(on_press=on_press, on_release=on_release) as kl:
        kl.join()
        ml.stop()

    events_path = os.path.join(save_dir, "events.json")
    with open(events_path, "w", encoding="utf-8") as f:
        json.dump(events, f, indent=2, ensure_ascii=False)
    return events_path
