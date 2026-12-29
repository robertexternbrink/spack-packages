# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RSparsevctrs(RPackage):
    """Sparse Vectors for Use in Data Frames."""

    cran = "sparsevctrs"

    license("MIT")

    version("0.4.0", sha256="d55229e16c1d5980764cab0d098cd11bb9c8674ecb3b9784d1e8a59813b684b9")

    depends_on("c", type="build")

    depends_on("r@4.1:", type=("build", "run"))
    depends_on("r-cli@3.4.0:", type=("build", "run"))
    depends_on("r-rlang@1.1.0:", type=("build", "run"))
    depends_on("r-vctrs", type=("build", "run"))
