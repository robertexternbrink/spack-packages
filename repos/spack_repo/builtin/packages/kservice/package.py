# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kservice(CMakePackage):
    """KDE Frameworks library for discovering services from desktop files."""

    homepage = "https://invent.kde.org/frameworks/kservice"
    url = "https://download.kde.org/stable/frameworks/6.33/kservice-6.33.0.tar.xz"

    license("LGPL-2.0-only AND LGPL-2.0-or-later")

    version("6.33.0", sha256="193c2c8840c6384e7d947dff473a8f7e5a681b2b8484e72182d7705758198104")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.33:", type="build")
    depends_on("gettext", type="build")
    depends_on("kdoctools@6.33:", type="build")
    depends_on("qt-base@6.10:")
    depends_on("kconfig@6.33:")
    depends_on("kcoreaddons@6.33:")
    depends_on("ki18n@6.33:")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kservice-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
        ]
