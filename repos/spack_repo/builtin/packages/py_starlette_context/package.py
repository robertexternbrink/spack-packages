# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyStarletteContext(PythonPackage):
    """Access context in Starlette"""

    homepage = "https://github.com/tomwojcik/starlette-context"
    pypi = "starlette-context/starlette_context-0.3.5.tar.gz"

    license("MIT")

    version("0.5.1", sha256="f6025753f8ede041778b2f2c3823e2da9df3c2d94832575bcb59374216b7c2b2")
    version("0.3.5", sha256="e6b9f905823860e9e36c013dbfcf770562f3b88bec21cb861fef2e0bd0615697")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@0.5:")
    depends_on("py-setuptools", type="build", when="@:0.3.5")
    depends_on("py-hatchling", type="build", when="@0.5:")
    depends_on("py-starlette", type=("build", "run"))
    depends_on("py-starlette@0.27:", type=("build", "run"), when="@0.4:")
