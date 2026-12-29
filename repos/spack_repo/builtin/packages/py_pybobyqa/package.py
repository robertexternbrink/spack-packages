# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPybobyqa(PythonPackage):
    """Py-BOBYQA is a flexible package for solving bound-constrained general
    objective minimization, without requiring derivatives of the objective."""

    homepage = "https://github.com/numericalalgorithmsgroup/pybobyqa/"
    pypi = "Py-BOBYQA/Py-BOBYQA-1.3.tar.gz"

    version(
        "1.5.0",
        sha256="3c7719b68b28834ea6d538f54603f6a891263f7c21f1a673de79e3a5e0e7e413",
        url="https://files.pythonhosted.org/packages/source/P/Py-BOBYQA/py_bobyqa-1.5.0.tar.gz",
    )
    version("1.3", sha256="7b0b27b7b9a7cfef94557c8832c0c30757e86764e32878677427381f0691a8fb")

    depends_on("python@3.8:", type=("build", "run"), when="@1.4.1:")
    depends_on("py-setuptools", type="build", when="@:1.4.0")
    depends_on("py-setuptools@61:", type=("build", "run"), when="@1.4.1:")
    depends_on("py-scipy@0.17:", type=("build", "run"))
    depends_on("py-pandas@0.17:", type=("build", "run"))
    depends_on("py-numpy@1.11:", type=("build", "run"))
