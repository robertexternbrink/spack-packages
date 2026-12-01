# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kio(CMakePackage):
    """KDE Frameworks library and workers for transparent file access."""

    homepage = "https://invent.kde.org/frameworks/kio"
    url = "https://download.kde.org/stable/frameworks/6.32/kio-6.32.0.tar.xz"

    license("GPL-2.0-only AND LGPL-2.0-only AND LGPL-2.1-only AND BSD-2-Clause")

    version("6.32.0", sha256="d16d302a3db7a140703082f0a9a7c7127a5bff795c497f2ae7f8cbb53b100b59")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("gettext", type="build")
    depends_on("qt-tools@6.10: +designer", type="build")
    depends_on("qt-base@6.10: +gui +network +widgets")
    depends_on("qt-base +dbus", when="platform=linux")
    depends_on("kdbusaddons@6.32:", when="platform=linux")
    depends_on("util-linux@2.26:", when="platform=linux")
    depends_on("acl", when="platform=linux")
    depends_on("karchive@6.32:")
    depends_on("kbookmarks@6.32:")
    depends_on("kcolorscheme@6.32:")
    depends_on("kcompletion@6.32:")
    depends_on("kconfig@6.32:")
    depends_on("kcoreaddons@6.32:")
    depends_on("kcrash@6.32:")
    depends_on("kdoctools@6.32:")
    depends_on("kguiaddons@6.32:")
    depends_on("ki18n@6.32:")
    depends_on("kiconthemes@6.32:")
    depends_on("kitemviews@6.32:")
    depends_on("kjobwidgets@6.32:")
    depends_on("kservice@6.32:")
    depends_on("kwidgetsaddons@6.32:")
    depends_on("kwindowsystem@6.32:")
    depends_on("libxml2")
    depends_on("libxslt")
    depends_on("solid@6.32:")

    def cmake_args(self):
        return [self.define("BUILD_TESTING", self.run_tests)]

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
        env.prepend_path("QT_PLUGIN_PATH", self.prefix.lib.plugins)
