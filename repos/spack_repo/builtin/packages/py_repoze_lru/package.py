# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRepozeLru(PythonPackage):
    """A tiny LRU cache implementation and decorator"""

    pypi = "repoze.lru/repoze.lru-0.7.tar.gz"

    version(
        "0.8",
        sha256="a252408cd93fe670c88d6665b96fe5d42e071dba2507a1f21a1e609ae4fa891a",
        url="https://files.pythonhosted.org/packages/source/r/repoze.lru/repoze_lru-0.8.tar.gz",
    )
    version("0.7", sha256="0429a75e19380e4ed50c0694e26ac8819b4ea7851ee1fc7583c8572db80aff77")

    variant("docs", default=False, description="Build docs")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@0.8:")
    depends_on("python@2.7:2.8,3.4:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@0.8:")
    depends_on("py-sphinx", type="build", when="+docs")
