# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySphinxautomodapi(PythonPackage):
    """Provides Sphinx directives to autogenerate API documentation pages"""

    homepage = "https://sphinx-automodapi.readthedocs.io/en/latest/"
    pypi = "sphinx-automodapi/sphinx-automodapi-0.9.tar.gz"

    license("BSD-3-Clause")

    version(
        "0.22.1",
        sha256="48fb115a7189eff121b2f77027d2d8e59fdbde2f0d1ef3c9adf6c57c3bb86131",
        url="https://files.pythonhosted.org/packages/source/s/sphinx-automodapi/sphinx_automodapi-0.22.1.tar.gz",
    )
    version("0.9", sha256="71a69e1a7ab8d849f416d7431db854d7b1925f749ba6345bc7d88f288892871d")

    depends_on("python@3.10:", type=("build", "run"), when="@0.22:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77.0.1:", type="build", when="@0.21:")
    depends_on("py-setuptools-scm@8:", type="build", when="@0.19:")
    depends_on("py-packaging", type=("build", "run"), when="@0.19:")
    depends_on("py-sphinx@1.3:", type=("build", "run"))
    depends_on("py-sphinx@5:", type=("build", "run"), when="@0.22:")
