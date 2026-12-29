# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNodeSemver(PythonPackage):
    """python version of node-semver (https://github.com/isaacs/node-semver)"""

    homepage = "https://github.com/podhmo/python-semver"
    pypi = "node-semver/node-semver-0.8.1.tar.gz"

    license("MIT")

    version(
        "0.9.2",
        sha256="46f12d239f0f255adb8ac17f95112a4670317aad80e91db53ce6e9e9385490ae",
        url="https://files.pythonhosted.org/packages/source/n/node-semver/node_semver-0.9.2.tar.gz",
    )
    version("0.9.0", sha256="04aa0b0016dbc06748d6378c42d8cf82a343415bd9fca6284f488041d08b33bb")
    version("0.8.1", sha256="281600d009606f4f63ddcbe148992e235b39a69937b9c20359e2f4a2adbb1e00")
    version("0.6.1", sha256="4016f7c1071b0493f18db69ea02d3763e98a633606d7c7beca811e53b5ac66b7")

    depends_on("python@3:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
