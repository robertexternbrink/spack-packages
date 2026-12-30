# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class GstPluginsBad(MesonPackage):
    """Additional GStreamer plugins and the GstPlay playback library."""

    homepage = "https://gstreamer.freedesktop.org/"
    url = "https://gstreamer.freedesktop.org/src/gst-plugins-bad/gst-plugins-bad-1.28.10.tar.xz"

    license("LGPL-2.1-or-later")

    version("1.28.10", sha256="d1f977b31a955f2e4056bf76e4140aedb6514dd4ac6cf827677053b6778b37ae")

    variant("introspection", default=True, description="Build GObject introspection data")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("meson@1.4:", type="build")
    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python@3:", type="build")
    with when("@=1.28.10"):
        depends_on("gstreamer@=1.28.10", type=("build", "link", "run"))
        depends_on("gst-plugins-base@=1.28.10", type=("build", "link", "run"))

    depends_on("gstreamer+introspection", when="+introspection")
    depends_on("gst-plugins-base+introspection", when="+introspection")
    depends_on("gobject-introspection", when="+introspection", type="build")
    depends_on("glib@2.64:")
    depends_on("liborc@0.4.34:")

    def meson_args(self):
        gl = "enabled" if self.spec["gst-plugins-base"].satisfies("+gl") else "disabled"
        return [
            "-Dauto_features=disabled",
            f"-Dgl={gl}",
            "-Ddoc=disabled",
            "-Dexamples=disabled",
            "-Dnls=enabled",
            "-Dorc=enabled",
            "-Dtests=disabled",
            ("-Dintrospection=" + ("enabled" if "+introspection" in self.spec else "disabled")),
        ]

    def setup_build_environment(self, env):
        if "+introspection" in self.spec:
            env.prepend_path("XDG_DATA_DIRS", self.spec["gstreamer"].prefix.share)
            env.prepend_path("XDG_DATA_DIRS", self.spec["gst-plugins-base"].prefix.share)

    def setup_run_environment(self, env):
        env.prepend_path("GST_PLUGIN_PATH_1_0", self.prefix.lib.join("gstreamer-1.0"))
        if "+introspection" in self.spec:
            env.prepend_path("GI_TYPELIB_PATH", self.prefix.lib.join("girepository-1.0"))
