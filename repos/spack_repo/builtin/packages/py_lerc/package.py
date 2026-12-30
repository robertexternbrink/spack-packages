# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLerc(PythonPackage):
    """Limited Error Raster Compression."""

    homepage = "https://github.com/Esri/lerc"
    pypi = "lerc/lerc-0.1.0.tar.gz"

    license("Apache-2.0")

    version("4.3.1", sha256="38daedd29f8ad4648fe7176a5a0a846b6b9472d26ada08c626dde899cece0806")
    version("4.0.1", sha256="dc4c243db0cd1d5c9df612f69bd75b880679aa0b575b347c491f1ec5bc891e41")
    version("0.1.0", sha256="46cac3f5a0194518f49a52e3ae073093fc85b0d79396383b64b1f9dba4aeacc1")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("python@3.11:", when="@4.3:", type=("build", "run"))
    depends_on("py-wheel", when="@4.3:", type="build")
    depends_on("py-numpy@2.3:2", when="@4.3:", type=("build", "run"))
    depends_on("lerc@4.3:", when="@4.3:", type=("link", "run"))

    def url_for_version(self, version):
        if version >= Version("4.1"):
            return f"https://github.com/Esri/lerc/archive/refs/tags/v{version}.tar.gz"
        return super().url_for_version(version)

    @property
    def build_directory(self):
        if self.spec.satisfies("@4.3:"):
            return join_path(self.stage.source_path, "OtherLanguages", "Python")
        return self.stage.source_path

    @when("@4.3:")
    def patch(self):
        # Do not copy upstream prebuilt libraries into the source-built wheel.
        filter_file(
            r"^PLATFORMS = .*", "PLATFORMS = []", join_path(self.build_directory, "setup.py")
        )
        filter_file(
            "lercDll = ct.CDLL (_get_lib())",
            f"lercDll = ct.CDLL({self.spec['lerc'].libs[0]!r})",
            join_path(self.build_directory, "lerc", "_lerc.py"),
            string=True,
        )
