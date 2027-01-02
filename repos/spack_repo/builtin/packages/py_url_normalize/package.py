# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUrlNormalize(PythonPackage):
    """URL normalization for Python."""

    homepage = "https://github.com/niksite/url-normalize"
    pypi = "url-normalize/url-normalize-1.4.3.tar.gz"

    license("MIT")

    version("4.1.0", sha256="3e689a0a37ca780e60c119b8d17b104780da207f05e4dbb3aaffaab8cf9de2ba")
    version("1.4.3", sha256="d23d3a070ac52a67b83a1c59a0e68f8608d1cd538783b401bc9de2c0fac999b2")

    depends_on("python@3.6:3", type=("build", "run"))
    depends_on("python@3.8:", when="@2:", type=("build", "run"))
    depends_on("python@3.10:", when="@3:", type=("build", "run"))
    depends_on("python@3.11:", when="@3.1:", type=("build", "run"))
    depends_on("py-poetry@0.12:", when="@:1", type="build")
    depends_on("py-setuptools@42:", when="@2:", type="build")
    depends_on("py-setuptools@77:", when="@3:", type="build")
    depends_on("py-wheel", when="@2:", type="build")

    depends_on("py-six", when="@:1", type=("build", "run"))
    depends_on("py-idna@3.3:", when="@2:", type=("build", "run"))
    depends_on("py-idna@3.20:", when="@3.1:", type=("build", "run"))

    def url_for_version(self, version):
        if version >= Version("2"):
            return f"https://files.pythonhosted.org/packages/source/u/url-normalize/url_normalize-{version}.tar.gz"
        return super().url_for_version(version)
