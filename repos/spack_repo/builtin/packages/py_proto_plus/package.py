# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyProtoPlus(PythonPackage):
    """Beautiful, Pythonic protocol buffers."""

    homepage = "https://github.com/googleapis/proto-plus-python"
    pypi = "proto-plus/proto_plus-1.29.0.tar.gz"

    version("1.29.0", sha256="cfb4e62ad7e13dd18f346cabbda00cab39930d36a05791fd81ddb074d6ee884f")
    version("1.23.0", sha256="89075171ef11988b3fa157f5dbd8b9cf09d65fffee97e29ce403cd8defba19d2")

    depends_on("python@3.10:", when="@1.29:", type=("build", "run"))
    depends_on("py-protobuf@3.19:4", when="@:1.28", type=("build", "run"))
    depends_on("py-protobuf@6.33.5:7", when="@1.29:", type=("build", "run"))

    depends_on("py-setuptools", type="build")

    def url_for_version(self, version):
        if version < Version("1.25.0"):
            return f"https://files.pythonhosted.org/packages/source/p/proto-plus/proto-plus-{version}.tar.gz"
        return super().url_for_version(version)
