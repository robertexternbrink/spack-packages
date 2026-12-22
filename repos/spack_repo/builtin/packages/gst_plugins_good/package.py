# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class GstPluginsGood(MesonPackage):
    """GStreamer plugins including WebM, Matroska, VP8, and VP9."""

    homepage = "https://gstreamer.freedesktop.org/"
    url = "https://gstreamer.freedesktop.org/src/gst-plugins-good/gst-plugins-good-1.28.10.tar.xz"

    license("LGPL-2.1-or-later")

    version("1.28.10", sha256="1d5b4eadb355abebc73007431040802697331f50800b301369dcdbe1435ecd80")

    variant("vpx", default=True, description="Build VP8 and VP9 codecs for WebM playback")

    # Static libvpx can omit pthreads from its public pkg-config flags.
    # Meson links the codec probes and the plugin separately, so both need threads.
    patch("vpx-threads.patch", when="@=1.28.10 +vpx")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("meson@1.4:", type="build")
    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python@3:", type="build")
    depends_on("gstreamer@=1.28.10", type=("build", "link", "run"))
    depends_on("gst-plugins-base@=1.28.10", type=("build", "link", "run"))
    depends_on("glib@2.64:")
    depends_on("zlib-api")
    depends_on("liborc@0.4.34:")
    depends_on("flac@1.1.4:")
    depends_on("jpeg")
    depends_on("libpng")
    depends_on("libvpx@1.7.0:", when="+vpx")

    # These plugins do not need optional external libraries.
    _builtin_plugins = (
        "alpha",
        "apetag",
        "audiofx",
        "audioparsers",
        "auparse",
        "autodetect",
        "avi",
        "cutter",
        "debugutils",
        "deinterlace",
        "dtmf",
        "effectv",
        "equalizer",
        "flv",
        "flx",
        "goom",
        "goom2k1",
        "icydemux",
        "id3demux",
        "imagefreeze",
        "interleave",
        "isomp4",
        "law",
        "level",
        "matroska",
        "monoscope",
        "multifile",
        "multipart",
        "replaygain",
        "rtp",
        "rtpmanager",
        "rtsp",
        "shapewipe",
        "smpte",
        "spectrum",
        "udp",
        "videobox",
        "videocrop",
        "videofilter",
        "videomixer",
        "wavenc",
        "wavparse",
        "xingmux",
        "y4m",
    )

    def meson_args(self):
        args = [
            "-Dauto_features=disabled",
            "-Ddoc=disabled",
            "-Dexamples=disabled",
            "-Dflac=enabled",
            "-Djpeg=enabled",
            "-Dnls=enabled",
            "-Dorc=enabled",
            "-Dpng=enabled",
            "-Dtests=disabled",
            ("-Dvpx=" + ("enabled" if "+vpx" in self.spec else "disabled")),
        ]
        return args + [f"-D{plugin}=enabled" for plugin in self._builtin_plugins]

    def setup_run_environment(self, env):
        env.prepend_path("GST_PLUGIN_PATH_1_0", self.prefix.lib.join("gstreamer-1.0"))
