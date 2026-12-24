# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBackportsZstd(PythonPackage):
    """Backport of Python's compression.zstd module."""

    homepage = "https://github.com/rogdham/backports.zstd"
    pypi = "backports_zstd/backports_zstd-1.9.0.tar.gz"

    license("PSF-2.0")

    version("1.9.0", sha256="18d072683dbfb748642acb90a42a115d67486892828ef39601d1ccd35e7bbe66")

    depends_on("c", type="build")
    depends_on("py-setuptools@80:", type="build")
    depends_on("python@3.10:3.13", type=("build", "run"))
    depends_on("zstd@1.6.0: libs=shared")

    def config_settings(self, spec, prefix):
        return {"--build-option": "--system-zstd"}
