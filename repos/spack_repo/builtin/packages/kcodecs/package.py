# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kcodecs(CMakePackage):
    """KDE Frameworks library for text encoding and decoding."""

    homepage = "https://invent.kde.org/frameworks/kcodecs"
    url = "https://download.kde.org/stable/frameworks/6.33/kcodecs-6.33.0.tar.xz"

    license("LGPL-2.0-only AND LGPL-2.0-or-later AND LGPL-2.1-or-later AND MIT")

    version("6.33.0", sha256="76f0addfb5874986937ac56dced732e22b26d0e85217fa53c7d176999ba1d8a5")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.33:", type="build")
    depends_on("qt-tools@6.10: +linguist", type="build")
    depends_on("qt-base@6.10:")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kcodecs-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
        ]
