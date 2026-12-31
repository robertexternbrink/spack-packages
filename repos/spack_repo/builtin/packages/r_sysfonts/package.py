# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RSysfonts(RPackage):
    """Loading Fonts into R."""

    cran = "sysfonts"

    license("GPL-2.0-only")

    version("0.8.9", sha256="52459c34a625a049d22ea6d6ab799428b954783da04a7c4487d47684b8659f88")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")

    depends_on("freetype")
    depends_on("libpng")
    depends_on("zlib-api")
