# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kguiaddons(CMakePackage):
    """KDE frameworks utilities for Qt GUI applications."""

    homepage = "https://api.kde.org/kguiaddons-index.html"
    url = "https://download.kde.org/stable/frameworks/6.32/kguiaddons-6.32.0.tar.xz"

    license("LGPL-3.0-only")

    version("6.32.0", sha256="ea1bf879d181e498d1786451234a0e58827f35cfb4c667661412cd551741e81a")

    with when("platform=linux"):
        variant("x11", default=True, description="Build X11 integration")
        variant("wayland", default=True, description="Build Wayland integration")
        variant("dbus", default=True, description="Build XDG portal support through D-Bus")
        variant("python", default=True, description="Build Python bindings")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:+gui")
    depends_on("qt-base+dbus", when="+dbus")

    with when("+x11"):
        depends_on("libx11")
        depends_on("libxcb")

    with when("+wayland"):
        depends_on("pkgconfig", type="build")
        depends_on("qt-base+wayland")
        depends_on("wayland@1.9:")
        depends_on("wayland-protocols@1.39:", type="build")
        depends_on("plasma-wayland-protocols@1.15:", type="build")

    with when("+python"):
        extends("python@3.9:", type=("build", "link", "run"))
        depends_on("py-pyside6@6.10:", type=("build", "link", "run"))
        depends_on("llvm+clang", type="build")
        depends_on("py-build", type="build")
        depends_on("py-setuptools", type="build")
        depends_on("py-wheel", type="build")

    def cmake_args(self):
        args = [
            self.define("BUILD_TESTING", self.run_tests),
            self.define("WITH_X11", "+x11" in self.spec),
            self.define("WITH_WAYLAND", "+wayland" in self.spec),
            self.define("USE_DBUS", "+dbus" in self.spec),
            self.define("BUILD_PYTHON_BINDINGS", "+python" in self.spec),
        ]
        if "+python" in self.spec:
            pyside_sites = join_path(
                self.spec["py-pyside6"].prefix, self.spec["python"].package.platlib
            )
            python_executable = self.spec["python"].command.path
            args.extend(
                [
                    self.define("Python_EXECUTABLE", python_executable),
                    self.define("Python3_EXECUTABLE", python_executable),
                    self.define(
                        "PySide6_DIR",
                        join_path(pyside_sites, "PySide6", "lib", "cmake", "PySide6"),
                    ),
                    self.define(
                        "Shiboken6_DIR",
                        join_path(pyside_sites, "shiboken6", "lib", "cmake", "Shiboken6"),
                    ),
                ]
            )
        return args
