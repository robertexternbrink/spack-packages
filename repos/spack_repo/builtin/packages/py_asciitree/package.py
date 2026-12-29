# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAsciitree(PythonPackage):
    """Draws ASCII trees."""

    homepage = "https://github.com/mbr/asciitree"
    pypi = "asciitree/asciitree-0.3.3.tar.gz"

    license("MIT")

    version("1.0.0", sha256="0c396808c13cab27b60cbe402b99ef37fa681c6b59d337a008719efa201cdd07")
    version("0.3.3", sha256="4aa4b9b649f85e3fcb343363d97564aa1fb62e249677f2e18a96765145cc0f6e")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77.0.3:", type="build", when="@0.4:")
