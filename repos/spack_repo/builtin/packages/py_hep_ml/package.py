# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHepMl(PythonPackage):
    """Machine Learning for High Energy Physics"""

    homepage = "https://github.com/arogozhnikov/hep_ml"
    pypi = "hep_ml/hep_ml-0.7.0.tar.gz"

    license("Apache-2.0")

    version("0.8.0", sha256="c86f19ef85090eb689a7a2c452477f45f1f1b3c3aa53df0aba4bbd077bfb8a9b")
    version("0.7.1", sha256="f13635dac09ffc32ae276af9c58ebf93c593dae3da25c4e456e10e965708320b")
    version("0.7.0", sha256="0402037064d78f5723106b385ad5f20df8f67cb312c57cb4ce3839c5616f328e")

    depends_on("python@3.9.1:", when="@0.8:", type=("build", "run"))

    depends_on("py-hatchling", when="@0.8:", type="build")
    depends_on("py-hatch-vcs", when="@0.8:", type="build")
    depends_on("py-setuptools", when="@:0.7", type="build")

    depends_on("py-numpy@1.9:", type=("build", "run"))
    depends_on("py-pandas@0.14:", type=("build", "run"))
    depends_on("py-pandas@1:", when="@0.8:", type=("build", "run"))
    depends_on("py-scikit-learn@0.19:", type=("build", "run"))
    depends_on("py-scikit-learn@1:", when="@0.8:", type=("build", "run"))
    depends_on("py-scipy@0.15:", type=("build", "run"))
    depends_on("py-scipy@1:", when="@0.8:", type=("build", "run"))
    depends_on("py-six", when="@:0.7", type=("build", "run"))
    depends_on("py-theano@1.0.2:", when="@:0.7", type=("build", "run"))
