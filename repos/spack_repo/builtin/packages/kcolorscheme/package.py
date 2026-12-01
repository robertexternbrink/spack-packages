# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kcolorscheme(CMakePackage):
    """KDE Frameworks library for applying color schemes to Qt applications."""

    homepage = "https://invent.kde.org/frameworks/kcolorscheme"
    url = "https://download.kde.org/stable/frameworks/6.32/kcolorscheme-6.32.0.tar.xz"

    license("LGPL-2.0-or-later")

    version("6.32.0", sha256="235c73afa46669c41cbe2e3a14c5a6ae1f8ad8cbb386b3f65261f65449d2b915")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("gettext", type="build")
    depends_on("qt-base@6.10: +gui")
    depends_on("kconfig@6.32:")
    depends_on("kguiaddons@6.32:")
    depends_on("ki18n@6.32:")

    def cmake_args(self):
        return [self.define("BUILD_TESTING", self.run_tests)]
