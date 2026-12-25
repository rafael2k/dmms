# DMMS — Dina (or Deprecated) MultiMedia System

DMMS is a fork of XMMS for modern Linux, maintained since 2014. It keeps
the classic GTK+ 1.2 interface, Winamp skins and XMMS plugins. The Debian
and Ubuntu packages include FLAC, MP4/AAC and Ogg Vorbis support.

![XMMS playing a stereo test with the analog VU meter showing left and right channel levels](docs/xmms-vu.png)

To show the meters, press **Ctrl+V**, select **Analog VU meter** and check
**Enable plugin**.

## Install on Debian or Ubuntu (amd64)

- **Debian 13** — Download the four runtime packages from the
  [latest release](https://github.com/rafael2k/dmms/releases/latest).
- **Ubuntu 24.04, Ubuntu 26.04 or Debian 13** — For the latest builds,
  download and extract the artifact for your distribution from a successful
  [GitHub Actions run](https://github.com/rafael2k/dmms/actions/workflows/packages.yml).

From a directory containing packages for just your distribution, run

```sh
sudo apt install ./libglib1.2_*.deb ./libgtk1.2-common_*.deb ./libgtk1.2_*.deb ./xmms_*.deb
xmms
```

<details>
<summary>Alternative Debian 13 APT repository</summary>

The [project repository](https://sdrtelecom.com.br/xmms/debian/amd64/) can
lag behind GitHub releases. It is unsigned. Use the following entry only
if you trust the repository, as `trusted=yes` bypasses APT authentication.

```sh
echo 'deb [trusted=yes] https://sdrtelecom.com.br/xmms/debian amd64/' | sudo tee /etc/apt/sources.list.d/xmms.list
sudo apt update
sudo apt install xmms
```

</details>

## Building from source

Install the development packages from the [GLib 1.2](https://github.com/rafael2k/glib1.2)
and [GTK+ 1.2](https://github.com/rafael2k/gtk1.2) forks. Both are available
in the package downloads as `libglib1.2-dev` and `libgtk1.2-dev`.

To build a Debian package from a Git checkout, run

```sh
sudo apt install build-essential devscripts
sudo apt build-dep .
debuild -us -uc -b
```

For a direct GNU Autotools build, install the same build dependencies and run

```sh
autoreconf -fi
mkdir -p build
cd build
../configure --prefix=/usr/local --enable-vumeter
make -j"$(nproc)"
make check
```

Skip `autoreconf -fi` when using a release tarball that includes `configure`.
Run `../configure --help` for plugin options.

## Using XMMS

The [original XMMS manual](docs/XMMS.md) covers
[keyboard shortcuts](docs/XMMS.md#311-key-bindings),
[skins](docs/XMMS.md#23-skin-installation) and
[playlists](docs/XMMS.md#32-playlist-editor).
