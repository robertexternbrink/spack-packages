# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RShowtextdb(RPackage):
    """Font files for showtext."""

    cran = "showtextdb"

    license("Apache-2.0+")

    version("3.0", sha256="027f5d0ab91eb27c72b6e918a2915b6087f7408b66c1630d69b3e507dd609642")

    depends_on("r-sysfonts@0.7:", type=("build", "run"))
