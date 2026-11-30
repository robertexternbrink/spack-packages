# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class Libxfixes(AutotoolsPackage, XorgPackage):
    """This package contains header files and documentation for the XFIXES
    extension.  Library and server implementations are separate."""

    homepage = "https://gitlab.freedesktop.org/xorg/lib/libXfixes"
    xorg_mirror_path = "lib/libXfixes-5.0.2.tar.gz"
    git = "https://gitlab.freedesktop.org/xorg/lib/libXfixes.git"

    license("MIT")

    maintainers("wdconinc")

    version(
        "6.0.2",
        sha256="39f115d72d9c5f8111e4684164d3d68cc1fd21f9b27ff2401b08fddfc0f409ba",
        url="https://www.x.org/releases/individual/lib/libXfixes-6.0.2.tar.xz",
    )
    version("5.0.3", sha256="9ab6c13590658501ce4bd965a8a5d32ba4d8b3bb39a5a5bc9901edffc5666570")
    version("5.0.2", sha256="ad8df1ecf3324512b80ed12a9ca07556e561b14256d94216e67a68345b23c981")

    depends_on("c", type="build")

    depends_on("libx11@1.6:")

    depends_on("xproto", type=("build", "link"), when="@:5")
    depends_on("fixesproto@5.0:", type=("build", "link"), when="@5")
    depends_on("xextproto", type="build", when="@:5")
    depends_on("xorgproto", type=("build", "link"), when="@6:")
    depends_on("pkgconfig", type="build")
    depends_on("util-macros", type="build")
