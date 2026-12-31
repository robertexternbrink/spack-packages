# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RFru(RPackage):
    """Fit random forests and calculate variable importance."""

    cran = "fru"

    license("GPL-3.0-only")

    version("1.0.1", sha256="e8eef97efea28c5fb55fa23a0657c31cf04d3597880d48da01263e0dd0a13ebd")

    depends_on("c", type="build")
    depends_on("gmake", type="build")
    depends_on("rust@1.85:", type="build")
