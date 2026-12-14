# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Cairomm(MesonPackage, AutotoolsPackage):
    """Cairomm is a C++ wrapper for the cairo graphics library."""

    homepage = "https://www.cairographics.org/cairomm/"
    url = "https://cairographics.org/releases/cairomm-1.6.4.tar.gz"

    license("LGPL-2.0-or-later AND MPL-1.1")

    build_system(
        conditional("meson", when="@1.14:"),
        conditional("autotools", when="@:1.13"),
        default="meson",
    )

    version("1.18.1", sha256="e0e996a979ee52c840dca3ee74f5d005e3259b94ddce58f255d3b6f47c8cb41d")
    # Pangomm 2.38.1 requires cairomm-1.0 >= 1.12.
    version("1.14.6", sha256="7e0d5c7f29175d573a03ab5c45aef63f48dd91a5caf335a404cd763e4b7cea4a")
    version("1.6.4", sha256="3cb2c898d0ceb94ad2deb722b50a3a6ee46abdda741ecd6e5a40517c85ecea4c")
    version("1.6.2", sha256="068edc1743d92ff1d102141ba7597ba02a47379f9cb97799b0c3310848b56eff")

    depends_on("cxx", type="build")  # generated
    depends_on("pkgconfig", type="build")

    with when("build_system=autotools"):
        depends_on("c", type="build")
        depends_on("diffutils", type="build")
        depends_on("file", type="build")
        depends_on("libsigcpp")

    depends_on("meson@0.60:", type="build", when="@1.14.6:1.14")
    depends_on("meson@0.62:", type="build", when="@1.18:")
    depends_on("cairo")
    depends_on("cairo@1.12:", when="@1.14.2:")
    depends_on("cairo@1.14:", when="@1.18:")
    depends_on("libsigcpp@2.6:2.98", when="@1.14")
    depends_on("sigcpp@3:", when="@1.16:")

    def url_for_version(self, version):
        if Version("1.14") <= version < Version("1.15") or version >= Version("1.16"):
            return f"https://cairographics.org/releases/cairomm-{version}.tar.xz"
        return super().url_for_version(version)

    @run_before("configure", when="build_system=autotools")
    def use_file_from_path(self):
        # The generated libtool probes hard-code /usr/bin/file.
        configure = join_path(self.stage.source_path, "configure")
        filter_file("/usr/bin/file", "file", configure, string=True)
