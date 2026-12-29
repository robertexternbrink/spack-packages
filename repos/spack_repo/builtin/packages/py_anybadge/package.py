# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAnybadge(PythonPackage):
    """Python project for generating badges for your projects"""

    homepage = "https://github.com/jongracecox/anybadge"
    pypi = "anybadge/anybadge-1.14.0.tar.gz"

    version("1.18.0", sha256="1f275a1aa14a8d04d1043b420550504eb72d44d222fea78e2a6a0347f8a2e6e3")
    version("1.16.0", sha256="f4e95eca834482f9932f9020ac2fe04a5ca863728b446324a8d35b1e67faab71")
    version("1.14.0", sha256="47f06e0a6320d3e5eac55c712dc0bab71b9ed85353c591d448653c5a0740783f")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@61:", type="build", when="@1.17:")
    depends_on("py-setuptools-scm@7:", type="build", when="@1.17:")
    depends_on("py-packaging", type="run")
