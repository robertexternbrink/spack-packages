# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Karchive(CMakePackage):
    """KDE Frameworks archive and compression library for Qt."""

    homepage = "https://invent.kde.org/frameworks/karchive"
    url = "https://download.kde.org/stable/frameworks/6.33/karchive-6.33.0.tar.xz"

    license("LGPL-2.0-or-later")

    version("6.33.0", sha256="0d084f20f3977f3cb94aa2cceb49204178fe65bd273ac0339e784b66cec5ef59")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.33:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("qt-tools@6.10: +linguist", type="build")
    depends_on("qt-base@6.10:")
    depends_on("bzip2")
    depends_on("openssl")
    depends_on("xz")
    depends_on("zlib-api")
    depends_on("zstd")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/karchive-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
        ]
