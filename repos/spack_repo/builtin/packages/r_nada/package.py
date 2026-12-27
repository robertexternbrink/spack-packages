# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RNada(RPackage):
    """Nondetects and Data Analysis for Environmental Data.

    Contains methods described by Dennis Helsel in his book "Nondetects And
    Data Analysis: Statistics for Censored Environmental Data"."""

    cran = "NADA"

    version("1.6-1.2", sha256="837dc66bc880285985ce1c0da9897f437207fad6ec69c3f0879fbaf4a4ace2b4")
    version("1.6-1.1", sha256="670ff6595ba074ed0a930b7a09624d5ef20616379a20e768c1a7b37332aee44a")

    depends_on("r@2.10:", type=("build", "run"))
    depends_on("r-survival", type=("build", "run"))
