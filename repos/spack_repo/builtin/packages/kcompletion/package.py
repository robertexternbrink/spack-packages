# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kcompletion(CMakePackage):
    """KDE Frameworks text completion widgets for Qt."""

    homepage = "https://invent.kde.org/frameworks/kcompletion"
    url = "https://download.kde.org/stable/frameworks/6.33/kcompletion-6.33.0.tar.xz"

    license("LGPL-2.0-or-later AND LGPL-2.1-or-later")

    version("6.33.0", sha256="852e5b5f42f3e3d4142e59bae9793499a64d4f4b0060b4b48654ace924984bae")

    variant("designer", default=True, description="Build the Qt Designer widget plugin")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.33:", type="build")
    depends_on("qt-tools@6.10:+linguist", type="build")
    depends_on("qt-tools+designer", when="+designer", type=("build", "link"))
    depends_on("qt-base@6.10: +gui +widgets")
    depends_on("kcodecs@6.33:")
    depends_on("kconfig@6.33:")
    depends_on("kwidgetsaddons@6.33:")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kcompletion-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("BUILD_TESTING", self.run_tests),
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("KDE_INSTALL_QTPLUGINDIR", "lib/plugins"),
            self.define_from_variant("BUILD_DESIGNERPLUGIN", "designer"),
        ]

    def setup_run_environment(self, env):
        if "+designer" in self.spec:
            env.prepend_path("QT_PLUGIN_PATH", self.prefix.lib.plugins)
