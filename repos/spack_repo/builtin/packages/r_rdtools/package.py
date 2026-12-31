# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RRdtools(RPackage):
    """Parse and manipulate R documentation files."""

    cran = "rdtools"

    license("MIT")

    version("0.1.0", sha256="90fdaef0c78ad322ca76f4b401c68b4028c2437cd51a1b6ccbf411d9c66c094b")

    depends_on("c", type="build")

    depends_on("r@4.0:", type=("build", "run"))
