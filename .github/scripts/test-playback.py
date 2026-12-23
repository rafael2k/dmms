"""Exercise the installed Debian packages under Xvfb without audio hardware."""

import math
import os
from pathlib import Path
import struct
import subprocess
import tempfile
import time
import wave


def check_packages():
    root = Path(__file__).resolve().parents[2]
    # Minimal containers can exclude translations when installing a .deb.
    locales = root / "debian/xmms/usr/share/locale"
    for language in (root / "po/LINGUAS").read_text().split():
        catalog = locales / language / "LC_MESSAGES/xmms.mo"
        if not catalog.is_file():
            raise RuntimeError(f"Missing translation: {catalog}")

    plugins = set(Path("/usr/lib/xmms").glob("*/*.so"))
    if len(plugins) < 20:
        raise RuntimeError(f"Expected at least 20 plugins, found {len(plugins)}")
    return plugins


def check_playback(home, plugins):
    env = dict(os.environ, HOME=str(home), TMPDIR=str(home))
    (home / ".xmms").mkdir()
    (home / "output").mkdir()
    (home / ".xmms/config").write_text(
        "[xmms]\noutput_plugin=libdisk_writer.so\nuse_realtime=FALSE\n"
        f"[disk_writer]\nfile_path={home}/output\n"
    )
    source = home / "tone.wav"
    output = home / "output/tone.wav"
    with wave.open(str(source), "wb") as audio:
        audio.setparams((2, 2, 44100, 0, "NONE", "not compressed"))
        audio.writeframes(b"".join(
            struct.pack("<hh", int(2000 * math.sin(t)), int(1800 * math.cos(t)))
            for t in (2 * math.pi * i / 100 for i in range(44100))
        ))

    player = subprocess.Popen(["xmms", source], env=env)
    try:
        deadline = time.monotonic() + 15
        while not output.exists() or output.stat().st_size < source.stat().st_size:
            if player.poll() is not None or time.monotonic() > deadline:
                raise RuntimeError("XMMS failed to write the complete WAV")
            time.sleep(0.1)
        maps = Path(f"/proc/{player.pid}/maps").read_text()
        missing = [p.name for p in plugins if str(p) not in maps]
        if missing:
            raise RuntimeError(f"Plugins failed to load: {missing}")
        subprocess.run(["xmms", "--quit"], env=env, check=True, timeout=5)
        if player.wait(timeout=5) != 0:
            raise RuntimeError("XMMS failed to exit cleanly")
    finally:
        if player.poll() is None:
            player.kill()
            player.wait()

    if source.read_bytes() != output.read_bytes():
        raise RuntimeError("Disk Writer output differs from the input WAV")
    print(f"Loaded {len(plugins)} plugins and reproduced the WAV byte for byte.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        check_playback(Path(directory), check_packages())
