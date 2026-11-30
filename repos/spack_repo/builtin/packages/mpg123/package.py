# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Mpg123(AutotoolsPackage):
    """MPEG audio decoder library and command-line player."""

    homepage = "https://www.mpg123.de/"
    url = "https://www.mpg123.de/download/mpg123-1.33.7.tar.bz2"

    license("LGPL-2.1-only")

    version("1.33.7", sha256="31d0e35a4ca567ec9b5ebda6c3062bb4435d6d3eacd6ef0d95cadd7854dc03ee")

    variant("programs", default=True, description="Build the player and audio output tools")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("alsa-lib", when="platform=linux +programs")

    def configure_args(self):
        if self.spec.satisfies("~programs"):
            return ["--disable-components", "--enable-libmpg123"]
        if self.spec.satisfies("platform=linux"):
            return ["--with-audio=alsa"]
        return []
