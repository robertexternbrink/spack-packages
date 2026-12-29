# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyh5md(PythonPackage):
    """Read and write H5MD files."""

    homepage = "https://github.com/pdebuyl/pyh5md"
    pypi = "pyh5md/pyh5md-1.0.0.tar.gz"

    version("1.2.0", sha256="aa887e75402ce9e1eaeef7a614af5ca3e576413be26374262c45450b84412abf")
    version("1.0.0", sha256="424cb9737464db5f49996b3be2371e718bf2a27dec0440870bc89591817015d2")

    depends_on("py-setuptools", type="build")
    depends_on("py-h5py", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@1.2.0:")
    depends_on("py-setuptools-scm", type="build", when="@1.2.0:")
