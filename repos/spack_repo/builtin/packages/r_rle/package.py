# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RRle(RPackage):
    """Common Functions for Run-Length Encoded Vectors.

    Common 'base' and 'stats' methods for 'rle' objects, aiming to make it
    possible to treat them transparently as vectors."""

    cran = "rle"

    license("GPL-3.0-only")

    version("0.10.0", sha256="191799a80f3a833dcad0ffe0e6ea73bfce3c1a7cd4c6e00839687a0e695834ab")
    version("0.9.2", sha256="803cbe310af6e882e27be61d37d660dbe5910ac1ee1eff61a480bcf724a04f69")

    depends_on("c", type="build")  # generated

    depends_on("r@3.5:", type=("build", "run"))
