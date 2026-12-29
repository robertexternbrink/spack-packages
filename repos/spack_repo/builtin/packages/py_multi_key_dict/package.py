# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMultiKeyDict(PythonPackage):
    """Multi key dictionary implementation"""

    homepage = "https://github.com/formiaczek/multi_key_dict"
    pypi = "multi_key_dict/multi_key_dict-2.0.3.tar.gz"

    version("2.0.4", sha256="34b0fece445cae0147f0dcd542290ec8cab83a800535890a6b7c615c0c779d08")
    version("2.0.3", sha256="deebdec17aa30a1c432cb3f437e81f8621e1c0542a0c0617a74f71e232e9939e")

    # pip silently replaces distutils with setuptools
    depends_on("py-setuptools", type="build")
    depends_on("python@3.6:", type=("build", "run"), when="@2.0.4:")
    depends_on("py-setuptools@77:", type="build", when="@2.0.4:")
