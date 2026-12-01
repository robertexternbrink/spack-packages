# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kiconthemes(CMakePackage):
    """KDE frameworks interfaces and widgets for icon themes."""

    homepage = "https://api.kde.org/kiconthemes-index.html"
    url = "https://download.kde.org/stable/frameworks/6.32/kiconthemes-6.32.0.tar.xz"

    license("LGPL-2.0-only AND GPL-2.0-only")

    version("6.32.0", sha256="1bd4fe3246af5527c136afc650703e5231b8b2de32ca1eac48fa310adece8db8")

    variant("qml", default=True, description="Build the QML plugin with Qt Quick")
    variant("designer", default=True, description="Build the Qt Designer widget plugin")
    variant("breeze", default=True, description="Provide the Breeze icon set")
    variant("dbus", default=True, when="platform=linux", description="Build D-Bus support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("gettext", type="build")
    depends_on("extra-cmake-modules@6.32:", type="build")
    depends_on("qt-base@6.10:+gui+widgets")
    depends_on("qt-base+dbus", when="+dbus")
    depends_on("qt-declarative@6.10:", when="+qml", type=("build", "link", "run"))
    depends_on("qt-tools@6.10:+designer", when="+designer")
    depends_on("qt-svg@6.10:")
    depends_on("karchive@6.32:")
    depends_on("kcolorscheme@6.32:")
    depends_on("kconfig@6.32:+gui")
    depends_on("ki18n@6.32:")
    depends_on("kwidgetsaddons@6.32:")
    depends_on("breeze-icons@6.32:", when="+breeze", type=("build", "link", "run"))

    def cmake_args(self):
        return [
            self.define("BUILD_TESTING", self.run_tests),
            self.define_from_variant("KICONTHEMES_USE_QTQUICK", "qml"),
            self.define_from_variant("BUILD_DESIGNERPLUGIN", "designer"),
            self.define_from_variant("USE_BreezeIcons", "breeze"),
            self.define("USE_DBUS", "+dbus" in self.spec),
            self.define("KDE_INSTALL_QTPLUGINDIR", "lib/plugins"),
            self.define("KDE_INSTALL_QMLDIR", "lib/qml"),
        ]

    def setup_run_environment(self, env):
        env.prepend_path("QT_PLUGIN_PATH", self.prefix.lib.plugins)
        if "+qml" in self.spec:
            env.prepend_path("QML_IMPORT_PATH", self.prefix.lib.qml)
