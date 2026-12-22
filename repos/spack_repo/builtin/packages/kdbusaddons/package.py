# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kdbusaddons(CMakePackage):
    """KDE frameworks utilities for Qt applications that use D-Bus."""

    homepage = "https://api.kde.org/kdbusaddons-index.html"
    url = "https://download.kde.org/stable/frameworks/6.33/kdbusaddons-6.33.0.tar.xz"

    license("LGPL-2.0-or-later AND (LGPL-2.1-only OR LGPL-3.0-only)")

    version("6.33.0", sha256="6676bfec56e74b0136dd13a1c9f2fc14bfdf22292c3cf02ab59678e4e71a1660")

    variant("x11", default=True, when="platform=linux", description="Build with X11 support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.33:", type="build")
    depends_on("qt-base@6.10:+dbus")
    depends_on("qt-base+gui", when="+x11")
    depends_on("qt-tools@6.10:+linguist", type="build")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kdbusaddons-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("BUILD_TESTING", self.run_tests),
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("WITH_X11", "+x11" in self.spec),
        ]
