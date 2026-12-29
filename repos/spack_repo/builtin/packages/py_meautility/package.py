# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMeautility(PythonPackage):
    """Python package for multi-electrode array (MEA) handling and stimulation."""

    homepage = "https://github.com/alejoe91/MEAutility"
    pypi = "meautility/MEAutility-1.5.1.tar.gz"

    license("GPL-3.0-or-later")

    version(
        "1.5.3",
        sha256="6af6c3d6e9200c4be19718641f52422fbdadb13fcb7acae2a59e969f90eeeaf3",
        url="https://files.pythonhosted.org/packages/source/m/meautility/meautility-1.5.3.tar.gz",
    )
    version("1.5.1", sha256="de12cc9c1772d3321e941af78e6bfb36cdcb5702a7b1272a852cc95f413bbfcb")

    depends_on("python@3.8:", type=("build", "run"), when="@1.5.2:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@62:", type="build", when="@1.5.2:")
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-pyyaml", type=("build", "run"))
    depends_on("py-matplotlib", type=("build", "run"))
