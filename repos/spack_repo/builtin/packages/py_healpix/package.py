# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHealpix(PythonPackage):
    """Python and C package for HEALPix discretisation of the sphere"""

    homepage = "https://github.com/ntessore/healpix"
    pypi = "healpix/healpix-2024.2.tar.gz"

    license("BSD-3-Clause", checked_by="Chrismarsh")

    version("2025.1", sha256="733f16f30c15d911c8209f4045f0b0934e5fcafa63b8b39d62e425a036adccea")
    version("2024.2", sha256="dc908dd39080a088476bfc451b6dcfe9ad015851473b8d97177bf698e4748ae3")

    depends_on("py-setuptools@61.0:", type="build")
    depends_on("py-setuptools@64:", type="build", when="@2025.1:")
    depends_on("py-numpy@2:", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@2025.1:")
    depends_on("py-setuptools-scm@8:", type="build", when="@2025.1:")
