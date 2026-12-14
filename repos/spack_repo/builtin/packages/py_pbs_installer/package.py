# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPbsInstaller(PythonPackage):
    """Find and install Python Standalone Builds."""

    homepage = "https://github.com/frostming/pbs-installer"
    pypi = "pbs_installer/pbs_installer-2026.12.11.tar.gz"

    license("MIT")

    version(
        "2026.12.11",
        sha256="8c1edbac2a6d7d0b5bf525bc2b22c59d4ea5c16f1876f3adff96d1e712eaf8f1",
    )

    variant("download", default=False, description="Download Python distribution archives")
    variant("install", default=False, description="Extract Python distribution archives")

    depends_on("py-pdm-backend", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:")
        depends_on("py-httpx2@2.14:2", when="+download")
        depends_on("py-backports-zstd@1:", when="+install ^python@:3.13")
