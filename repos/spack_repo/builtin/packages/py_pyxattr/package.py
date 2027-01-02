# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyxattr(PythonPackage):
    """Python interface to filesystem extended attributes."""

    homepage = "https://pyxattr.k1024.org/"
    pypi = "pyxattr/pyxattr-0.9.0.tar.gz"

    license("LGPL-2.1-or-later")

    version("0.9.0", sha256="9e459f91268bc97daa6ccd49f3f96cfd1189e52d072cca66cb685c6bdf3d7516")

    depends_on("c", type="build")
    depends_on("python@3.9:", type=("build", "run"))
    depends_on("py-setuptools@77:", type="build")
