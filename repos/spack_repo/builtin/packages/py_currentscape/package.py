# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCurrentscape(PythonPackage):
    """Module to easily plot the currents in electrical neuron models."""

    homepage = "https://github.com/BlueBrain/Currentscape"
    git = "https://github.com/BlueBrain/Currentscape.git"
    pypi = "currentscape/currentscape-1.0.12.tar.gz"

    license("Apache-2.0")

    version("1.0.28", sha256="6b24c8cd122f47c6ccb2bfb6c36aa15ec7a65764e70ec4730b4ec1d8966d6f86")
    version("1.0.12", sha256="d83c5a58074e4d612553472a487e5d1d2854dc4d5c161817c6bafdf4a5988011")

    depends_on("python@3.8:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@1.0.21:")
    depends_on("py-setuptools", type=("build", "run"), when="@:1.0.15")
    depends_on("py-setuptools@64:", type="build", when="@1.0.16:")
    depends_on("py-setuptools-scm", type="build")
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-matplotlib", type=("build", "run"))
    depends_on("py-palettable", type=("build", "run"))
