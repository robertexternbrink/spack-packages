# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestMypy(PythonPackage):
    """Mypy static type checker plugin for Pytest."""

    homepage = "https://github.com/dbader/pytest-mypy"
    pypi = "pytest-mypy/pytest-mypy-0.4.2.tar.gz"

    license("MIT")

    version(
        "1.1.0",
        sha256="b9f4237c0311eec507c48986dde2d776f399c98fdb92dae5c93f96c19bcae0e4",
        url="https://files.pythonhosted.org/packages/source/p/pytest-mypy/pytest_mypy-1.1.0.tar.gz",
    )
    version("0.4.2", sha256="5a5338cecff17f005b181546a13e282761754b481225df37f33d37f86ac5b304")

    depends_on("python@3.4:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@1.1:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@80:", type="build", when="@1.1:")
    depends_on("py-setuptools-scm@8:", type="build", when="@1.1:")
    depends_on("py-filelock@3:", type=("build", "run"), when="@1:")
    depends_on("py-pytest@2.8:", type=("build", "run"))
    depends_on("py-pytest@7:", type=("build", "run"), when="@1:")
    depends_on("py-mypy@0.500:", when="@:0 ^python@:3.7", type=("build", "run"))
    depends_on("py-mypy@0.700:", when="@:0 ^python@3.8:", type=("build", "run"))
    depends_on("py-mypy@1:", type=("build", "run"), when="@1:")
