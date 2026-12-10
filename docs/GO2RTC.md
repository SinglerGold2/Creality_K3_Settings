# Camera with go2rtc

The K3 camera is a Creality WebRTC camera on port 8000. Fluidd cannot play it directly. go2rtc has a native Creality source and can restream it as WebRTC, HLS, MJPEG or RTSP.

go2rtc runs on any always-on Linux host in the same network as the printer: a Raspberry Pi, a NAS, a small server or a Docker host. It does not have to be the printer, and it is not tied to any particular machine.

## 1. Install go2rtc

With Docker:

```yaml
services:
  go2rtc:
    image: alexxit/go2rtc
    network_mode: host
    restart: unless-stopped
    volumes:
      - ./go2rtc.yaml:/config/go2rtc.yaml
```

Or download the binary from the go2rtc releases.

## 2. Configure the printer

`go2rtc.yaml`:

```yaml
streams:
  k3: webrtc:http://<printer-ip>:8000/call/webrtc_local#format=creality
```

Replace `<printer-ip>` with the printer's address. Use a fixed address or a DHCP reservation.

## 3. Test

Open `http://<go2rtc-host>:1984/` and select `k3`, or fetch a snapshot:

```bash
curl -o frame.jpg "http://<go2rtc-host>:1984/api/frame.jpeg?src=k3"
```

A JPEG around 1280x720 means the source works.

## 4. Add the camera in Fluidd

Settings > Cameras > Add camera:

| Field | Value |
|---|---|
| Type | WebRTC (go2rtc) |
| Stream URL | `http://<go2rtc-host>:1984/stream.html?src=k3` |
| Snapshot URL | `http://<go2rtc-host>:1984/api/frame.jpeg?src=k3` |
| Aspect ratio | 16:9 |

The stream URL must keep `?src=k3`. Fluidd builds the WebSocket for the stream from it.

## Notes

- Turn off the Creality AI detection if the stream does not start. It holds the camera.
- go2rtc uses port 1984 and 8555 TCP/UDP. Allow them in the firewall.
- One stream per printer. Use a different name for each printer.
- The host must be reachable from the browser that opens Fluidd.
- On this firmware, Fluidd may hide the camera after a reload because the bundled Moonraker does not return the `enabled` flag. The stream itself is fine; add the camera again in Settings > Cameras.
