# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kcrash(CMakePackage):
    """KDE frameworks library for application crash handling."""

    homepage = "https://api.kde.org/kcrash-index.html"
    url = "https://download.kde.org/stable/frameworks/6.33/kcrash-6.33.0.tar.xz"

    license("LGPL-2.0-or-later")

    version("6.33.0", sha256="4ce5e146185f01044cc31b3b06ad7b1c3e089e06f06cdd2de2ee79264c769559")

    variant("x11", default=True, when="platform=linux", description="Build with X11 support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.33:", type="build")
    depends_on("kcoreaddons@6.33:")
    depends_on("qt-base@6.10:+gui")
    depends_on("libx11", when="+x11")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kcrash-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("WITH_X11", "+x11" in self.spec),
        ]
