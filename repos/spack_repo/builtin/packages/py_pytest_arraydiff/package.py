# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPytestArraydiff(PythonPackage):
    """pytest plugin to help with comparing array output from tests"""

    homepage = "https://github.com/astropy/pytest-arraydiff"
    pypi = "pytest-arraydiff/pytest-arraydiff-0.3.tar.gz"

    version(
        "0.7.0",
        sha256="70e2a9183af5b4f05f694727beb30eb5fc6712632b240ef259ec60984a629b1a",
        url="https://files.pythonhosted.org/packages/source/p/pytest-arraydiff/pytest_arraydiff-0.7.0.tar.gz",
    )
    version("0.3", sha256="de2d62f53ecc107ed754d70d562adfa7573677a263216a7f19aa332f20dc6c15")

    depends_on("python@3.9:", type=("build", "run"), when="@0.7:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77.0.1:", type="build", when="@0.7:")
    depends_on("py-setuptools-scm", type="build", when="@0.4:")
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-six", type=("build", "run"), when="@:0.3")
    depends_on("py-pytest", type=("build", "run"))
    depends_on("py-pytest@6.2:", type=("build", "run"), when="@0.7:")
