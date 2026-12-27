# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RGamm4(RPackage):
    """Generalized Additive Mixed Models using 'mgcv' and 'lme4'.

    Estimate generalized additive mixed models via a version of function gamm()
    from 'mgcv', using 'lme4' for estimation."""

    cran = "gamm4"

    license("GPL-2.0-or-later")

    version("0.3-0", sha256="6f3acc837d58f7a3093f94f0124166f980022ad1abcbca9b8173f22a95e76eb3")
    version("0.2-6", sha256="57c5b66582b2adc32f6a3bb6a259f5b95198e283a96d966a6007e8e48b380c89")

    depends_on("r@2.9.0:", type=("build", "run"))
    depends_on("r@4.4.0:", type=("build", "run"), when="@0.2-7:")
    depends_on("r-matrix", type=("build", "run"))
    depends_on("r-matrix@1.7-0:", type=("build", "run"), when="@0.2-7:")
    depends_on("r-lme4@1.0:", type=("build", "run"))
    depends_on("r-mgcv@1.7-23:", type=("build", "run"))
    depends_on("r-mgcv@1.9-2:", type=("build", "run"), when="@0.2-7:")
