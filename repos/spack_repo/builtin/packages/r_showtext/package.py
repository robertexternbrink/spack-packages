# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RShowtext(RPackage):
    """Using Fonts More Easily in R Graphs."""

    cran = "showtext"

    license("Apache-2.0+")

    version("0.9-8", sha256="42dc18aa4daf639795ea0fa06946a2770b52bc5ce2b4d6819899aa7c46e5e350")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")

    depends_on("freetype")
    depends_on("libpng")
    depends_on("zlib-api")

    depends_on("r-showtextdb@2.0:", type=("build", "run"))
    depends_on("r-sysfonts@0.7.1:", type=("build", "run"))
