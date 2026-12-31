# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RMetabook(RPackage):
    """Datasets and examples for Meta-Analysis with R."""

    cran = "metabook"

    license("GPL-2.0-or-later")

    version("0.2-0", sha256="e2a1df75688ae3530a268d3afaed4c30af37bed8b899821325c71197db85fdb5")

    depends_on("r@4.0.0:", type=("build", "run"))
