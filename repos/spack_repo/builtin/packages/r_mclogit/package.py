# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RMclogit(RPackage):
    """Multinomial Logit Models, with or without Random Effects or
    Overdispersion.

    Provides estimators for multinomial logit models in their conditional logit
    and baseline logit variants, with or without random effects, with or
    without overdispersion. Random effects models are estimated using the PQL
    technique (based on a Laplace approximation) or the MQL technique (based on
    a Solomon-Cox approximation). Estimates should be treated with caution if
    the group sizes are small."""

    cran = "mclogit"

    license("GPL-2.0-only")

    version("0.9.15", sha256="c6a6179546869d944d2bb51a3d171d9eb15ee0375cf09067703a8dfe296c7faf")
    version("0.9.6", sha256="9adc5f6d8649960abe009c30d9b4c448ff7d174c455a594cbf104a33d5a36f69")

    depends_on("r-matrix", type=("build", "run"))
    depends_on("r-memisc", type=("build", "run"))
    depends_on("r-mass", type=("build", "run"), when="@0.9.15:")
    depends_on("r-nlme", type=("build", "run"), when="@0.9.15:")
