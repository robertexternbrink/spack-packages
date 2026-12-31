# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RMarquee(RPackage):
    """Parse and render Markdown in R graphics."""

    cran = "marquee"

    license("MIT")

    version("1.4.1", sha256="12148d0ee96458b97dc4fab6adec1976699ed10b18d8d62c5e41da6091968f31")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("r@4.1:", type=("build", "run"))
    depends_on("r-cli", type=("build", "run"))
    depends_on("r-cpp11", type="build")
    depends_on("r-glue", type=("build", "run"))
    depends_on("r-jpeg", type=("build", "run"))
    depends_on("r-lifecycle", type=("build", "run"))
    depends_on("r-png", type=("build", "run"))
    depends_on("r-rlang@1.1.0:", type=("build", "run"))
    depends_on("r-s7", type=("build", "run"))
    depends_on("r-systemfonts@1.3.3:", type=("build", "run"))
    depends_on("r-textshaping@1.1.0:", type=("build", "run"))
    depends_on("r-vctrs", type=("build", "run"))
