# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RCrs(RPackage):
    """Categorical Regression Splines."""

    cran = "crs"

    license("GPL-3.0-or-later")

    version("0.15-46", sha256="d48558df8c74ed9426538ca9e70b3818dcd433958c2eb62f9196758f82c74469")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("r-boot", type=("build", "run"))
    depends_on("r-quantreg", type=("build", "run"))
