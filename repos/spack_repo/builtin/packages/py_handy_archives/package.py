# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHandyArchives(PythonPackage):
    """Some handy archive helpers for Python."""

    homepage = "https://github.com/domdfcoding/handy-archives"
    pypi = "handy_archives/handy_archives-0.2.0.tar.gz"

    license("MIT")

    version("0.3.0", sha256="2a8d125cd9c42433b978384834f4a1df184a9e3bab68bf440df184b6dae12ff3")
    version("0.2.0", sha256="fba21101fd9e29d5e3b72823261aaae06b9350686f0d2067786d64dce73eb3f6")

    depends_on("py-flit-core@3.2:3", type="build")
    depends_on("python@3.7:", type=("build", "run"), when="@0.3.0:")
