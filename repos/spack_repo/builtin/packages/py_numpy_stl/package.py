# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNumpyStl(PythonPackage):
    """Library to make reading, writing and modifying both binary and ascii STL files easy"""

    homepage = "https://github.com/WoLpH/numpy-stl/"
    pypi = "numpy-stl/numpy-stl-2.10.1.tar.gz"

    license("BSD-3-Clause")

    version("4.1.4", sha256="d3985564c49a40e1ab7f07f8f85ee8ef8bef906f762f20cef377f1cdf6895d36")
    version("3.0.0", sha256="578b78eacb0529ac9aba2f17dcc363d58c7c3c5708710c18f8c1e9965f2e81ac")
    version("2.10.1", sha256="f6b529b8a8112dfe456d4f7697c7aee0aca62be5a873879306afe4b26fca963c")

    depends_on("c", type="build", when="@:3")
    depends_on("py-setuptools", type="build", when="@:3")
    with when("@4:"):
        depends_on("py-uv-build@0.11:", type="build")
        depends_on("py-uv-build@:0.11", when="@:4.1.1", type="build")
        depends_on("py-uv-build@:0", when="@:4.1", type="build")

    depends_on("python@3.10:", when="@4:", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-numpy@1.24:", when="@4:", type=("build", "run"))
    depends_on("py-python-utils@1.6.2:", when="@2.10.1", type=("build", "run"))
    depends_on("py-python-utils@3.4.5:", when="@3:", type=("build", "run"))
    depends_on("py-typing-extensions@4.1:", when="@4:", type=("build", "run"))

    def url_for_version(self, version):
        url = super().url_for_version(version)
        if version >= Version("3.1.2"):
            return url.replace("numpy-stl-", "numpy_stl-")
        return url
