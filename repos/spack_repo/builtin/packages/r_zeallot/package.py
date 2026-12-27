# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RZeallot(RPackage):
    """Multiple, Unpacking, and Destructuring Assignment.

    Provides a %<-% operator to perform multiple, unpacking, and destructuring
    assignment in R. The operator unpacks the right-hand side of an assignment
    into multiple values and assigns these values to variables on the left-hand
    side of the assignment."""

    cran = "zeallot"

    license("MIT")

    version("0.2.0", sha256="7f6b97dbb7cd762f76f7319b3e2b38f3d4206fe625d363da1b5f96c928da92bb")
    version("0.1.0", sha256="439f1213c97c8ddef9a1e1499bdf81c2940859f78b76bc86ba476cebd88ba1e9")

    depends_on("r@3.2:", type=("build", "run"), when="@0.2.0:")
