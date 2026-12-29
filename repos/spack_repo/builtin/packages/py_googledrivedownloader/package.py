# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGoogledrivedownloader(PythonPackage):
    """Minimal class to download shared files from Google Drive."""

    homepage = "https://github.com/ndrplz/google-drive-downloader"
    pypi = "googledrivedownloader/googledrivedownloader-0.4.tar.gz"

    license("MIT")

    version("1.1.0", sha256="100920eb4e9069b48bc2f0445edf2ebc52814bc8d410385d0b2c902cad64cc9b")
    version("0.4", sha256="4b34c1337b2ff3bf2bd7581818efbdcaea7d50ffd484ccf80809688f5ca0e204")

    depends_on("python@3.8:", type=("build", "run"), when="@1:")
    depends_on("py-setuptools", type="build", when="@:0")
    depends_on("py-hatchling", type="build", when="@1:")
    depends_on("py-requests", type=("build", "run"))
