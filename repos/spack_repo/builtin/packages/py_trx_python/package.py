# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTrxPython(PythonPackage):
    """Experiments with new file format for tractography."""

    homepage = "https://tee-ar-ex.github.io/trx-python/"
    pypi = "trx-python/trx-python-0.2.9.tar.gz"

    maintainers("ChristopherChristofi")

    license("BSD-2-Clause")

    version("0.6", sha256="434d53ca9ba347680ff334124c5882668f322660c75aba480e88bdbba8de349f")
    version("0.2.9", sha256="16b4104d7c991879c601f60e8d587decac50ce60388aae8d0c754a92136d1caf")

    depends_on("python@3.11:", when="@0.4:", type=("build", "run"))
    depends_on("py-setuptools@42.0:", type="build")
    depends_on("py-setuptools@64:", when="@0.4:", type="build")
    depends_on("py-setuptools-scm@3.4:+toml", type="build")
    depends_on("py-setuptools-scm@7:", when="@0.4:", type="build")
    with when("@:0.3"):
        depends_on("py-setuptools-scm", type="run")
        depends_on("py-setuptools-scm-git-archive", type="build")
        depends_on("py-packaging@19.0:", type="build")
        depends_on("py-cython@0.29:", type="build")
    depends_on("py-deepdiff", type=("build", "run"))
    depends_on("py-nibabel@5:", type=("build", "run"))
    depends_on("py-numpy@1.22:", type=("build", "run"))
    depends_on("py-typer@0.9:", when="@0.4:", type=("build", "run"))

    def url_for_version(self, version):
        name = "trx_python" if version >= Version("0.3") else "trx-python"
        return (
            f"https://files.pythonhosted.org/packages/source/t/trx-python/{name}-{version}.tar.gz"
        )
