# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RHere(RPackage):
    """A Simpler Way to Find Your Files.

    Constructs paths to your project's files. Declare the relative path of a
    file within your project with 'i_am()'. Use the 'here()' function as a
    drop-in replacement for 'file.path()', it will always locate the files
    relative to your project root."""

    cran = "here"

    license("MIT")

    version("1.0.2", sha256="71980aa294314d6e032e680dfd2a59f792cab6f8d414cce03f2e823819190c3d")
    version("1.0.1", sha256="08ed908033420d3d665c87248b3a14d1b6e2b37844bf736be620578c20ca346b")

    depends_on("r-rprojroot@2.0.2:", type=("build", "run"))
    depends_on("r-rprojroot@2.1.0:", type=("build", "run"), when="@1.0.2:")
