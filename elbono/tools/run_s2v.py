import time, shutil, sys
from gradio_client import Client, handle_file
img, aud, out = sys.argv[1:4]
for attempt in range(5):
    try:
        c = Client("Wan-AI/Wan2.2-S2V", verbose=False)
        j = c.submit(handle_file(img), handle_file(aud), "480P", api_name="/predict")
        t = time.time(); last = None
        while not j.done():
            s = j.status()
            print(f"STATUS a{attempt} {int(time.time()-t)}s code={s.code} rank={s.rank} queue={s.queue_size} eta={s.eta}", flush=True)
            if (s.rank, s.code) == last and time.time() - t > 600 and str(s.code).endswith("IN_QUEUE"):
                pass
            last = (s.rank, s.code)
            time.sleep(60)
        r = j.result(); shutil.copy(r["video"], out); print("SAVED", out, flush=True); break
    except Exception as e:
        print("RETRY after error:", repr(e)[:300], flush=True); time.sleep(10)
else:
    print("ERROR gave up", flush=True)
