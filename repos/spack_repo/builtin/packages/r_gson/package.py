# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RGson(RPackage):
    """Base Class and Methods for 'gson' Format.

    Proposes a new file format ('gson') for storing gene set and related
    information, and provides read, write and other utilities to process this
    file format."""

    cran = "gson"

    license("Artistic-2.0")

    version("0.2.2", sha256="583c5bce81f7d551b3bf8bcdfe868a5347a6b91c32e599189b62c701ba2427a3")
    version("0.1.0", sha256="14ddbee5be66d0b1dc178e41175a50ab6ed9ffed04d4361ecf5eef3548d9a381")
    version("0.0.9", sha256="f694765cd2872efb73dd7be66ef8e31395915f9b277f59e0891cff138777b118")

    depends_on("r-jsonlite", type=("build", "run"))
    depends_on("r-rlang", type=("build", "run"), when="@:0.2.1")
    depends_on("r-tidyr", type=("build", "run"), when="@:0.2.0")
    depends_on("r-yulab-utils@0.0.7:", type=("build", "run"), when="@0.2.0:")
