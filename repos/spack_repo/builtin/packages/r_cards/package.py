# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RCards(RPackage):
    """Analysis Results Data."""

    cran = "cards"

    license("Apache-2.0")

    version("0.9.0", sha256="a7262248e20d192b9bb9b0ce9d3b3fcd9661aeb32b5ae3fd74345c101f3b2d80")

    depends_on("r@4.1:", type=("build", "run"))
    depends_on("r-cli@3.6.5:", type=("build", "run"))
    depends_on("r-dplyr@1.1.4:", type=("build", "run"))
    depends_on("r-glue@1.8.0:", type=("build", "run"))
    depends_on("r-lifecycle@1.0.4:", type=("build", "run"))
    depends_on("r-pillar@1.6.1:", type=("build", "run"))
    depends_on("r-rlang@1.1.6:", type=("build", "run"))
    depends_on("r-tibble@3.0.0:", type=("build", "run"))
    depends_on("r-tidyr@1.3.1:", type=("build", "run"))
    depends_on("r-tidyselect@1.2.1:", type=("build", "run"))
    depends_on("r-vctrs@0.6.0:", type=("build", "run"))
