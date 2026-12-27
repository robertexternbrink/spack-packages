# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RCombinat(RPackage):
    """combinatorics utilities.

    routines for combinatorics."""

    cran = "combinat"

    license("GPL-2.0-only")

    version("0.0-9", sha256="430c1a340c7ef346d020454071bd953d3fcccd1bece8ecc87bc6c35361e07e81")
    version("0.0-8", sha256="1513cf6b6ed74865bfdd9f8ca58feae12b62f38965d1a32c6130bef810ca30c1")
