# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonSbomBackend(PythonPackage):
    """Add a software bill of materials to wheels built with Python build backends."""

    homepage = "https://python-sbom.readthedocs.io"
    pypi = "python_sbom_backend/python_sbom_backend-0.1.1.tar.gz"

    license("MIT")

    tags = ["build-tools"]

    version("0.1.1", sha256="d25108fe223a90102d039c10712698ce768edda94432db2d1dbf0f4e140bec49")

    depends_on("python@3.9:", type=("build", "run"))
    depends_on("py-uv-build@0.13", type="build")

    # The backend requests the generator dynamically when building wheels or sdists.
    depends_on("py-python-sbom@0.6:", when="^python@3.11:", type="run")
