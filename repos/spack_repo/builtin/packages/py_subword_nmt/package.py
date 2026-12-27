# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySubwordNmt(PythonPackage):
    """This repository contains preprocessing scripts to segment text into
    subword units."""

    # pypi only has the whl file.
    homepage = "https://github.com/joeynmt/joeynmt"
    url = "https://github.com/rsennrich/subword-nmt/archive/refs/tags/v0.3.7.zip"

    license("MIT")

    version("0.3.8", sha256="ea90813dc1292724d4cd57426640452e19c5461470a63653743122798d91fd53")
    version("0.3.7", sha256="5c3eafe8d85d872a3bbde722b130fb25db19cc7942561936bfae26b6daf51ba0")

    depends_on("py-setuptools", type="build")
    depends_on("py-mock", type=("build", "run"), when="@0.3.8:")
    depends_on("py-tqdm", type=("build", "run"), when="@0.3.8:")
