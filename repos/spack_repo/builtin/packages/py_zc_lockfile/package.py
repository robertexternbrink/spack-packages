# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyZcLockfile(PythonPackage):
    """Basic inter-process locks"""

    pypi = "zc.lockfile/zc.lockfile-1.4.tar.gz"

    license("ZPL-2.1")

    version("4.1", sha256="498f37d33a36d1b1534ea31a0fbe3b5d371c862baeb8805f467a6d39948011ef")
    version("1.4", sha256="95a8e3846937ab2991b61703d6e0251d5abb9604e18412e2714e1b90db173253")

    depends_on("python@3.9:", when="@4:", type=("build", "run"))
    depends_on("python@3.11:", when="@4.1:", type=("build", "run"))

    depends_on("py-setuptools", when="@:4.0", type=("build", "run"))
    depends_on("py-setuptools@78.1.1:", when="@4.1:", type="build")
    depends_on("py-setuptools@:81", when="@4.1", type="build")

    def url_for_version(self, version):
        url = super().url_for_version(version)
        if version >= Version("4.0"):
            return url.replace("zc.lockfile-", "zc_lockfile-")
        return url
