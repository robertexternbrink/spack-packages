# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFilterpy(PythonPackage):
    """This library provides Kalman filtering and various
    related optimal and non-optimal filtering software written
    in Python."""

    homepage = "https://github.com/rlabbe/filterpy/"
    pypi = "filterpy/filterpy-1.4.5.zip"

    license("MIT")

    version(
        "2.0.0",
        sha256="aadfffd65af3435244be6b50b8d373697deb9186a1d134e882430b59ea0a8553",
        url="https://files.pythonhosted.org/packages/source/f/filterpy/filterpy-2.0.0.tar.gz",
    )
    version("1.4.5", sha256="4f2a4d39e4ea601b9ab42b2db08b5918a9538c168cff1c6895ae26646f3d73b1")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@61:", type="build", when="@2.0.0:")
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))
    depends_on("py-matplotlib", type=("build", "run"))
