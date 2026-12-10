#!/usr/bin/env python3
"""Install the Creality K3 camera player and register it in Moonraker.

Runs on the printer. It writes a small WebRTC player to the printer's video
folder and registers it as an iframe webcam in Moonraker, using the printer's
own LAN address. No external server is needed.

Run it again if the printer's IP address changes.
"""
import json
import socket
import struct
import urllib.request

TARGET = '/mnt/SDCARD/cxsw/creality/userdata/delay_image/video/camera.html'
API = 'http://127.0.0.1:7125'
NAME = 'Creality CAM'

PAGE = r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>K3 camera</title>
<style>
  html, body { margin: 0; height: 100%; background: #000; overflow: hidden; }
  video { width: 100%; height: 100%; object-fit: contain; }
</style>
</head>
<body>
<video id="remoteVideos" autoplay playsinline muted></video>
<script>
  const pc = new RTCPeerConnection({ iceServers: [] });
  const video = document.getElementById('remoteVideos');
  pc.ontrack = event => { video.srcObject = event.streams[0]; };
  pc.onicecandidate = event => {
    if (event.candidate === null) sendOffer(pc.localDescription.sdp);
  };
  function sendOffer(sdp) {
    const xhttp = new XMLHttpRequest();
    xhttp.onreadystatechange = function () {
      if (this.readyState === 4 && this.status === 200) {
        try {
          const res = JSON.parse(atob(this.responseText));
          if (res.type === 'answer') {
            pc.setRemoteDescription(new RTCSessionDescription(res));
          }
        } catch (e) { console.log(e); }
      }
    };
    xhttp.open('POST', 'http://' + location.hostname + ':8000/call/webrtc_local');
    xhttp.setRequestHeader('Content-Type', 'plain/text');
    xhttp.send(btoa(JSON.stringify({ type: 'offer', sdp: sdp })));
  }
  pc.addTransceiver('video', { direction: 'sendrecv' });
  pc.createOffer().then(d => pc.setLocalDescription(d)).catch(console.log);
</script>
</body>
</html>
'''


def default_gateway():
    with open('/proc/net/route', encoding='utf-8') as handle:
        for line in handle.readlines()[1:]:
            fields = line.split()
            if len(fields) > 2 and fields[1] == '00000000':
                return socket.inet_ntoa(struct.pack('<L', int(fields[2], 16)))
    return None


def local_ip():
    gateway = default_gateway()
    if gateway:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            sock.connect((gateway, 80))
            return sock.getsockname()[0]
        finally:
            sock.close()
    return socket.gethostbyname(socket.gethostname())


def main():
    ip = local_ip()
    with open(TARGET, 'w', encoding='utf-8') as handle:
        handle.write(PAGE)
    webcam = {
        'name': NAME,
        'location': 'printer',
        'service': 'iframe',
        'target_fps': 15,
        'stream_url': f'http://{ip}/downloads/video/camera.html',
        'snapshot_url': '',
        'flip_horizontal': False,
        'flip_vertical': False,
        'rotation': 0,
        'icon': 'mdiWebcam',
    }
    body = json.dumps(webcam).encode('utf-8')
    request = urllib.request.Request(
        API + '/server/webcams/item',
        data=body,
        headers={'Content-Type': 'application/json'},
        method='POST',
    )
    with urllib.request.urlopen(request, timeout=10) as response:
        json.load(response)
    print('camera page:', TARGET)
    print('camera url: ', webcam['stream_url'])


main()
