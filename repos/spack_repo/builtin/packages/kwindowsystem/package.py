# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kwindowsystem(CMakePackage):
    """KDE frameworks APIs for interacting with the windowing system."""

    homepage = "https://api.kde.org/kwindowsystem-index.html"
    url = "https://download.kde.org/stable/frameworks/6.32/kwindowsystem-6.32.0.tar.xz"

    license("(LGPL-2.1-only OR LGPL-3.0-only) AND MIT")

    version("6.32.0", sha256="43a32eb940c740f5acc917ce24c4939ba08b9e08c26091dbb5577ad0ef74f3a0")

    variant("qml", default=True, description="Build QML bindings")
    with when("platform=linux"):
        variant("x11", default=True, description="Build the X11 backend")
        variant("wayland", default=True, description="Build the Wayland backend")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:+gui")
    depends_on("qt-tools@6.10:+linguist", type="build")
    depends_on("qt-declarative@6.10:", when="+qml", type=("build", "link", "run"))

    with when("+x11"):
        depends_on("libx11")
        depends_on("libxcb")
        depends_on("libxfixes")
        depends_on("xcb-util-keysyms")
        depends_on("xcb-util-wm")

    with when("+wayland"):
        depends_on("pkgconfig", type="build")
        depends_on("qt-base+wayland")
        depends_on("wayland")
        depends_on("libxkbcommon")
        depends_on("wayland-protocols@1.46:", type="build")
        depends_on("plasma-wayland-protocols", type="build")

    def cmake_args(self):
        return [
            self.define("BUILD_TESTING", self.run_tests),
            self.define_from_variant("KWINDOWSYSTEM_QML", "qml"),
            self.define("KWINDOWSYSTEM_X11", "+x11" in self.spec),
            self.define("KWINDOWSYSTEM_WAYLAND", "+wayland" in self.spec),
            self.define("KDE_INSTALL_QTPLUGINDIR", "lib/plugins"),
            self.define("KDE_INSTALL_QMLDIR", "lib/qml"),
        ]

    def setup_run_environment(self, env):
        if self.spec.satisfies("+x11") or self.spec.satisfies("+wayland"):
            env.prepend_path("QT_PLUGIN_PATH", self.prefix.lib.plugins)
        if "+qml" in self.spec:
            env.prepend_path("QML_IMPORT_PATH", self.prefix.lib.qml)
