# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RSftime(RPackage):
    """Classes and Methods for Simple Feature Objects that Have a Time Column.

    Classes and methods for spatial objects that have a registered time column,
    in particular for irregular spatiotemporal data. The time column can be of
    any type, but needs to be ordinal. Regularly laid out spatiotemporal data
    (vector or raster data cubes) are handled by package 'stars'."""

    cran = "sftime"

    version("0.3.2", sha256="5638d00fd4e54ef765e0cfc6c984a0b3b5d5cda74153258af91e350d1dbd9f4d")
    version("0.2-0", sha256="d82a1d750fb0fe7fe9962e520f00f8f969fe075a9bb53592180b4ff41430b1fa")

    depends_on("r-sf@1.0.7:", type=("build", "run"))
    depends_on("r-sf@1.0-9:", type=("build", "run"), when="@0.3.0:")
    depends_on("r@4.1.0:", type=("build", "run"), when="@0.3.2:")
