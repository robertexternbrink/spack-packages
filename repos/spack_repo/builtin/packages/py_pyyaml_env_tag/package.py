# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyyamlEnvTag(PythonPackage):
    """A custom YAML tag for referencing environment variables in YAML files."""

    homepage = "https://github.com/waylan/pyyaml-env-tag"
    pypi = "pyyaml_env_tag/pyyaml_env_tag-0.1.tar.gz"

    license("MIT")

    version("1.1", sha256="2eb38b75a2d21ee0475d6d97ec19c63287a7e140231e4214969d0eac923cd7ff")
    version("0.1", sha256="70092675bda14fdec33b31ba77e7543de9ddc88f2e5b99160396572d11525bdb")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@1:")
    depends_on("py-flit-core@2:3", type="build", when="@:0")
    depends_on("py-setuptools@77:", type="build", when="@1:")
    depends_on("py-pyyaml", type=("build", "run"))
