# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RGridpattern(RPackage):
    """Provides 'grid' grobs that fill in a user-defined area with various patterns.
    Includes enhanced versions of the geometric and image-based patterns originally
    contained in the 'ggpattern' package as well as original 'pch', 'polygon_tiling',
    'regular_polygon', 'rose', 'text', 'wave', and 'weave' patterns plus support for
    custom user-defined patterns."""

    cran = "gridpattern"

    license("MIT")

    version("1.6.2", sha256="92972f7b0579987bcc4b1aeab47909147c25ff395e598acc447bb97a87cebd94")
    version("1.3.1", sha256="2e67ff7c4e381a4ce60fbc368d1fd01917503a970f3179641501ccbb7d8acea5")

    depends_on("r-glue", type=("build", "run"))
    depends_on("r-memoise", type=("build", "run"))
    depends_on("r-png", type=("build", "run"))
    depends_on("r-rlang", type=("build", "run"))
    depends_on("r-rlang@1.0.0:", type=("build", "run"), when="@1.6.1:")
    depends_on("r-sf", type=("build", "run"))
    depends_on("r@4.1.0:", type=("build", "run"), when="@1.6.1:")
