**Hook API**

| Hook | What it does | Typical use |
|------|--------------|-------------|
| **`on_start`** | Called once, right after the sniffer starts. | Initialise data structures, log a banner, register other callbacks. |
| **`on_packet`** | Fired for every packet that passes your filter. | Inspect payloads (HTTP, DNS, etc.), compute stats, enqueue heavy work. |
| **`on_connect`** | Triggered when a new TCP/UDP connection is detected. | Log connections, update state tables, apply firewall rules. |
| **`on_disconnect`** | Fired when a connection closes (FIN/ACK, RST or timeout). | Clean up state, persist session data. |
| **`on_error`** | Invoked on an internal exception. | Log the error, attempt a graceful restart, notify admins. |
| **`on_timeout`** | Fires after the sniffer’s `timeout` period (if set). | Flush caches, rotate logs, emit heartbeats. |
| **`on_stop`** | Runs when sniffing ends (normal or error). | Persist state, close files/sockets, final cleanup. |

```python
from net_sniffer import Sniffer, HookEvent

sniffer = Sniffer(interface="eth0", filter="tcp")

def log_connect(event):
    print(f"[{event.time}] NEW {event.protocol} conn "
          f"{event.src_ip}:{event.src_port} -> "
          f"{event.dst_ip}:{event.dst_port}")

sniffer.register_hook(HookEvent.ON_CONNECT, log_connect)
sniffer.start()
```

**HookEvent Enum**

```python
class HookEvent(Enum):
    ON_START     = auto()
    ON_PACKET    = auto()
    ON_CONNECT   = auto()
    ON_DISCONNECT= auto()
    ON_ERROR     = auto()
    ON_TIMEOUT   = auto()
    ON_STOP      = auto()
```

**Tips**

- Keep callbacks lightweight; offload heavy work to workers or queues.
- Avoid blocking I/O in `on_packet`.
- Use thread‑safe structures if shared state is modified.
- Return from `on_error` instead of raising – the sniffer will keep running.
- Unit‑test hooks by mocking packets and event objects.

These hooks let you build custom monitoring, logging, or even firewall logic on top of a fast, cross‑platform packet capture engine.