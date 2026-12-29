# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RFds(RPackage):
    """Functional data sets."""

    cran = "fds"

    license("GPL-2.0-or-later")

    version("2.2", sha256="d6ab63f0f6a3b25ce64b50c770861dfb6cffa9fa5bdedea168a231344f849637")
    version("1.8", sha256="203a5e7671e542dcb83d4c75d0f4012aaebc32d54f94657afaf9e71e99dd0489")

    depends_on("r@3.4.0:", type=("build", "run"))
    depends_on("r@3.5.0:", type=("build", "run"), when="@2.0:")
    depends_on("r@4.0.0:", type=("build", "run"), when="@2.2:")
    depends_on("r-rcurl", type=("build", "run"), when="@:1.9")
    depends_on("r-rainbow", type=("build", "run"))
    depends_on("r-httr", type=("build", "run"), when="@2.0:")
