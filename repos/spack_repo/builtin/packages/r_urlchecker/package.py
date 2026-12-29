# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RUrlchecker(RPackage):
    """Run CRAN URL Checks from Older R Versions.

    Provide the URL checking tools available in R 4.1+ as a package for earlier
    versions of R. Also uses concurrent requests so can be much faster than the
    serial versions."""

    cran = "urlchecker"

    license("GPL-3.0-only")

    version("2.0.0", sha256="7a9e6137ded1c5be5d927e0ac91cb84a8922d37ece5757330f7f0d258e15378d")
    version("1.0.1", sha256="62165ddbe1b748b58c71a50c8f07fdde6f3d19a7b39787b9fa2b4f9216250318")

    depends_on("r@3.3:", type=("build", "run"))
    depends_on("r@4.1:", type=("build", "run"), when="@2.0.0:")
    depends_on("r-cli", type=("build", "run"))
    depends_on("r-curl", type=("build", "run"))
    depends_on("r-xml2", type=("build", "run"))
    depends_on("r-gitcreds", type=("build", "run"), when="@2.0.0:")
    depends_on("r-rlang@1.1.0:", type=("build", "run"), when="@2.0.0:")
