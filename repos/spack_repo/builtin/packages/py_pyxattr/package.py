# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyxattr(PythonPackage):
    """Python interface to filesystem extended attributes."""

    homepage = "https://pyxattr.k1024.org/"
    pypi = "pyxattr/pyxattr-0.8.1.tar.gz"

    license("LGPL-2.1-or-later")

    version("0.8.1", sha256="48c578ecf8ea0bd4351b1752470e301a90a3761c7c21f00f953dcf6d6fa6ee5a")

    depends_on("c", type="build")
    depends_on("python@3.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
