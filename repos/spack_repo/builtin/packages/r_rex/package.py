# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RRex(RPackage):
    """Friendly Regular Expressions.

    A friendly interface for the construction of regular expressions."""

    cran = "rex"

    license("MIT")

    version("1.2.2", sha256="5c6a6f9bc45507038ae528e71a7f6cd69a77c24c2fed86383a34fd5c86c2ee48")
    version("1.2.1", sha256="af42e649c06e4bbdba94d5a1870a7e8347903571c90cd5e5ca40f52307a3bfd6")
    version("1.2.0", sha256="06b491f1469078862e40543fd74e1d38b2e0fb61fdf01c8083add4b11ac2eb54")
    version("1.1.2", sha256="bd3c74ceaf335336f5dd04314d0a791f6311e421a2158f321f5aab275f539a2a")

    depends_on("r-lazyeval", type=("build", "run"), when="@:1.2.1")

    depends_on("r-magrittr", type=("build", "run"), when="@:1.1.2")
    depends_on("r-withr", type=("build", "run"), when="@1.2.2:")
