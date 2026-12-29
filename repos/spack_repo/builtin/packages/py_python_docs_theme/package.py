# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonDocsTheme(PythonPackage):
    """This is the theme for the Python documentation."""

    homepage = "https://docs.python.org/3/"
    pypi = "python-docs-theme/python-docs-theme-2018.7.tar.gz"

    license("PSF-2.0")

    version(
        "2026.9.1",
        sha256="575743d4c38f39c8615c564269bb3eac5856c1e0191e5798168656cff828ec59",
        url="https://files.pythonhosted.org/packages/source/p/python-docs-theme/python_docs_theme-2026.9.1.tar.gz",
    )
    version("2020.1", sha256="29c33ba393bdb9377910116a0c1cc329573a4e040227c58a3293d27928d8262a")
    version("2018.7", sha256="018a5bf2a7318c9c9a8346303dac8afc6bc212d92e86561c9b95a3372714155a")

    depends_on("python@3.12:", type=("build", "run"), when="@2025.4:")
    depends_on("py-setuptools", type="build", when="@:2023.2")
    depends_on("py-babel", type="build", when="@2026.7:")
    depends_on("py-hatchling", type="build", when="@2026.7:")
    depends_on("py-sphinx@7.3:", type=("build", "run"), when="@2025.4:")
