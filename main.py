import threading, time, logging
from keyboard_hook import start_hook, kbd_buffer
from net_sniffer import start_sniff, net_buffer
from mic_capture import start_audio, mic_buffer
from video_capture import start_video, vid_buffer

logging.basicConfig(level=logging.INFO,
                    format="%(asctime)s [%(levelname)5s] %(name)s: %(message)s")

def worker(name, target):
    t = threading.Thread(target=target, daemon=True)
    t.start()
    logging.getLogger("main").info(f"{name} thread started")

if __name__ == "__main__":
    # Start all capture threads
    worker("Keyboard", start_hook)
    worker("Network", lambda: start_sniff())          # or specify interface="eth0"
    worker("Audio", start_audio)
    worker("Video", lambda: start_video(cam_index=0))

    # Main loop – pull data from buffers and do something with it.
    while True:
        kbd = list(kbd_buffer)[:]
        net = list(net_buffer)[:]
        audio = list(mic_buffer)[:]
        video = list(vid_buffer)[:]

        if any([kbd, net, audio, video]):
            logging.info(f"Keystrokes={len(kbd)} "
                f"Packets={len(net)} "
                f"AudioChunks={len(audio)} "
                f"Frames={len(video)}")

        time.sleep(0.5)
