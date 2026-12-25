# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyprojectApi(PythonPackage):
    """An API to call PEP 517 build backends for pyproject.toml-based projects."""

    homepage = "https://pyproject-api.readthedocs.io"
    pypi = "pyproject-api/pyproject_api-1.14.1.tar.gz"

    license("MIT")

    version("1.14.1", sha256="dead4b9c575bffaa898c932c29ab9dd5ca90941d2d4afd0f5e22603ac9091d77")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-hatchling@1.32.4:", type="build")
    depends_on("py-hatch-vcs@0.5:", type="build")
    depends_on("py-hatch-fancy-pypi-readme@25.1:", type="build")
    depends_on("py-python-sbom-backend@0.1:", type="build")
    depends_on("py-packaging@26.3:", type=("build", "run"))
