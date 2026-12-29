# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestFilterSubpackage(PythonPackage):
    """Pytest plugin for filtering based on sub-packages."""

    homepage = "https://github.com/astropy/pytest-filter-subpackage"
    pypi = "pytest-filter-subpackage/pytest-filter-subpackage-0.1.2.tar.gz"

    license("BSD-3-Clause")

    version("0.2.0", sha256="3f468f1b36518128869b95deab661ba45ed6293854329fef14da4c8cac78af56")
    version("0.1.2", sha256="1faea36717803e524588d6c109d26d20d3b34422e8d6a96812758977dca01782")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.8:", type=("build", "run"), when="@0.2:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", type="build")

    depends_on("py-pytest@3:", type=("build", "run"))
    depends_on("py-pytest@4.6:", type=("build", "run"), when="@0.2:")
    depends_on("py-packaging", type=("build", "run"), when="@0.2:")
