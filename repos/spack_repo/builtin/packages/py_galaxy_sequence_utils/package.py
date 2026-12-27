# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGalaxySequenceUtils(PythonPackage):
    """Galaxy utilities for manipulating sequences Galaxy project."""

    homepage = "https://github.com/galaxyproject/sequence_utils"
    pypi = "galaxy-sequence-utils/galaxy_sequence_utils-1.1.5.tar.gz"

    license("CC-BY-3.0")

    version("1.2.0", sha256="103f0e25f5660793253d9ac540c2eb2d7ddc82d16aa0a62c0869b60033898410")
    version("1.1.5", sha256="c32bd91f6ff11ad6e8b62f8de309d695ef5c33a782afbf5122c1db7144ef1162")

    depends_on("python@3.5:", type=("build", "run"))
    depends_on("python@3.8:", type=("build", "run"), when="@1.2:")
    depends_on("py-setuptools", type="build")
