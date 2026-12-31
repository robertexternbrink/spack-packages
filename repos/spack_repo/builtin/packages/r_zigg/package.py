# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RZigg(RPackage):
    """Ziggurat random number generators for R and C++."""

    cran = "zigg"

    license("GPL-2.0-or-later")

    version("0.0.2", sha256="6ca47cc54af5b4decd80fbe420952c05c6aa7d3ddba9f489b8cccb2655082cec")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
