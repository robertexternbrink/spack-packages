# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RHypergeo(RPackage):
    """The Gauss Hypergeometric Function.

    The Gaussian hypergeometric function for complex numbers."""

    cran = "hypergeo"

    license("GPL-2.0-only")

    version("1.2-15", sha256="4b7d59c9566f67ca34d64a9ec6d0ae4a6a0a2b6a5e9d6a59621c9583daf2ac22")
    version("1.2-14", sha256="bf379a5d5543ca20b7ac779555f504a3b98f421abadf782676c161426e6570e4")

    depends_on("r@3.1.0:", type=("build", "run"))
    depends_on("r-elliptic@1.3-5:", type=("build", "run"))
    depends_on("r-contfrac@1.1-9:", type=("build", "run"))
    depends_on("r-desolve", type=("build", "run"))
    depends_on("r-rcpp@0.12.3:", type=("build", "run"), when="@1.2-15:")
    depends_on("r-rcpparmadillo", type="build", when="@1.2-15:")
    depends_on("c", type="build", when="@1.2-15:")
    depends_on("cxx", type="build", when="@1.2-15:")
