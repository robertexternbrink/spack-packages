# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RMarginaleffects(RPackage):
    """Calculate predictions, contrasts and marginal effects."""

    cran = "marginaleffects"

    license("GPL-3.0-or-later")

    version("1.0.0", sha256="950c3ca5398d22f2847cca8ec8c00b06c709b57d505eb249382d5addbaa350ff")

    depends_on("r@3.6.0:", type=("build", "run"))
    depends_on("r-backports", type=("build", "run"))
    depends_on("r-checkmate", type=("build", "run"))
    depends_on("r-data-table@1.16.4:", type=("build", "run"))
    depends_on("r-formula", type=("build", "run"))
    depends_on("r-generics", type=("build", "run"))
    depends_on("r-insight@1.3.0:", type=("build", "run"))
    depends_on("r-matrix", type=("build", "run"))
    depends_on("r-rlang", type=("build", "run"))
