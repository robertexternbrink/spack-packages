# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyspellchecker(PythonPackage):
    """Pure python spell checker based on work by Peter Norvig"""

    homepage = "https://github.com/barrust/pyspellchecker"
    pypi = "pyspellchecker/pyspellchecker-0.6.2.tar.gz"

    license("MIT")

    version("0.9.1", sha256="786c21f082d4059b139bca922cd6db6c85c800374b904b59a8f61d75a0a62d7f")
    version("0.6.2", sha256="af6a1d0393a175499475a873f31e52135f1efd5fc912c979101b795b3c2ee77f")

    depends_on("python@3.0:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@0.9:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@0.8.4:")
