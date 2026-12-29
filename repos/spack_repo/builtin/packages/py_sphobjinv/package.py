# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySphobjinv(PythonPackage):
    """Sphinx objects.inv Inspection/Manipulation Tool."""

    homepage = "https://github.com/bskinn/sphobjinv"
    pypi = "sphobjinv/sphobjinv-2.3.1.tar.gz"

    version("2.4", sha256="44d57e7e87e17d8c7b053c853dcc36f80cbf7d1fc152d57634fd7bcae38ca48a")
    version("2.3.1", sha256="1442a47fc93587a0177be95346904e388ef85a8366f90a1835a7c3eeeb122eb7")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@2.4:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@2.4:")
    depends_on("py-attrs@19.2:", type=("build", "run"))
    depends_on("py-certifi", type=("build", "run"))
    depends_on("py-jsonschema@3.0:", type=("build", "run"))
    depends_on("py-jsonschema@3.1.1:", type=("build", "run"), when="@2.4:")
