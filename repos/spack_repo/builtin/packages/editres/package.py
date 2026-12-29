# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class Editres(AutotoolsPackage, XorgPackage):
    """Dynamic resource editor for X Toolkit applications."""

    homepage = "https://cgit.freedesktop.org/xorg/app/editres"
    xorg_mirror_path = "app/editres-1.0.6.tar.gz"

    version("1.1.1", sha256="37b52131059675305abec03bde69dd72a9682e49547ea15425551a945275a399")
    version("1.0.8", sha256="2d56d6077bc767afa7e030feb2c372fe6be893fec4029a23f45a1d559fd846ae")
    version("1.0.6", sha256="85f4664ca582effb01ee972d006124569b757b9a08ae6608c3f45fc36b3b7b1a")

    depends_on("c", type="build")  # generated

    depends_on("libxaw")
    depends_on("libx11")
    depends_on("libxt")
    depends_on("libxmu")
    depends_on("libxmu@1.3:", when="@1.1:")
    depends_on("libxkbfile", when="@1.0.9:")

    depends_on("xproto@7.0.17:", type="build", when="@1.0.7:")
    depends_on("pkgconfig", type="build")
    depends_on("util-macros", type="build")

    def configure_args(self):
        return [f"--with-appdefaultdir={self.prefix.share}/X11/app-defaults"]
