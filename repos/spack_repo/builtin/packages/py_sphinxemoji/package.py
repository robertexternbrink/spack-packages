# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySphinxemoji(PythonPackage):
    """An extension to use emoji codes in your Sphinx documentation!"""

    homepage = "https://sphinxemojicodes.readthedocs.io"
    pypi = "sphinxemoji/sphinxemoji-0.2.0.tar.gz"
    license("BSD-3-Clause")

    version("0.3.2", sha256="814da89a9a7603b7e4d85c487c7381656fa83632f20065e5ed782ab1dbbb5083")
    version("0.2.0", sha256="27861d1dd7c6570f5e63020dac9a687263f7481f6d5d6409eb31ecebcc804e4c")

    depends_on("python@3.9:", type=("build", "run"), when="@0.3:")
    depends_on("py-setuptools", type="build")
    depends_on("py-sphinx@1.8:", type=("build", "run"))
    depends_on("py-sphinx@5:", type=("build", "run"), when="@0.3.1:")
