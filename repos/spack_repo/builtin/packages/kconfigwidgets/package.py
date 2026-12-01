# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kconfigwidgets(CMakePackage):
    """KDE Frameworks widgets for configuration dialogs and actions."""

    homepage = "https://invent.kde.org/frameworks/kconfigwidgets"
    url = "https://download.kde.org/stable/frameworks/6.32/kconfigwidgets-6.32.0.tar.xz"

    license("LGPL-2.0-only AND LGPL-2.1-only AND LGPL-2.0-or-later")

    version("6.32.0", sha256="9d7f60aec2c8153e944d0916852942abb7a28459146b1383f3c540e49dd3da8d")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("gettext", type="build")
    depends_on("qt-tools@6.10: +designer", type="build")
    depends_on("qt-base@6.10: +gui +widgets")
    depends_on("qt-base +dbus", when="platform=linux")
    depends_on("kcodecs@6.32:")
    depends_on("kcolorscheme@6.32:")
    depends_on("kconfig@6.32:")
    depends_on("kcoreaddons@6.32:")
    depends_on("kguiaddons@6.32:")
    depends_on("ki18n@6.32:")
    depends_on("kwidgetsaddons@6.32:")

    def cmake_args(self):
        return [self.define("BUILD_TESTING", self.run_tests)]
