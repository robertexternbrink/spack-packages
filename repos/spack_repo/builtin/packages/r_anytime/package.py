# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RAnytime(RPackage):
    """Anything to 'POSIXct' or 'Date' Converter.

    Convert input in any one of character, integer, numeric, factor, or ordered
    type into 'POSIXct' (or 'Date') objects, using one of a number of
    predefined formats, and relying on Boost facilities for date and time
    parsing."""

    cran = "anytime"

    license("GPL-2.0-or-later")

    version("0.3.13", sha256="8cb58bece2a164ac6232ba40c8050a7c160e9da5f0953148722abae8356f7715")
    version("0.3.9", sha256="1096c15249ac70997a8a41c37eeb2a6d38530621abeae05d3dcd96a8acc7574a")

    depends_on("cxx", type="build")  # generated

    depends_on("r@3.2.0:", type=("build", "run"))
    depends_on("r-rcpp@0.12.9:", type=("build", "run"))
    depends_on("r-rcpp@1.1.1:", type=("build", "run"), when="@0.3.13:")
    depends_on("r-bh", type=("build", "run"))
