# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RGgdist(RPackage):
    """Visualize distributions and uncertainty in ggplot2."""

    cran = "ggdist"

    license("GPL-3.0-or-later")

    version("3.3.3", sha256="f35563b2ab9799f47db9ae90da3434cc0fa436426e979d0f143308510dfd3673")

    depends_on("cxx", type="build")

    depends_on("r@4.0.0:", type=("build", "run"))
    depends_on("r-cli", type=("build", "run"))
    depends_on("r-distributional@0.3.2:", type=("build", "run"))
    depends_on("r-ggplot2@3.5.0:", type=("build", "run"))
    depends_on("r-glue", type=("build", "run"))
    depends_on("r-gtable", type=("build", "run"))
    depends_on("r-numderiv", type=("build", "run"))
    depends_on("r-quadprog", type=("build", "run"))
    depends_on("r-rcpp", type=("build", "run"))
    depends_on("r-rlang@0.3.0:", type=("build", "run"))
    depends_on("r-scales", type=("build", "run"))
    depends_on("r-tibble", type=("build", "run"))
    depends_on("r-vctrs", type=("build", "run"))
    depends_on("r-withr", type=("build", "run"))
