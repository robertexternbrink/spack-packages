# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLeather(PythonPackage):
    """Leather is the Python charting library for those who need charts now and
    don't care if they're perfect."""

    homepage = "https://leather.readthedocs.io/en/stable/"
    pypi = "leather/leather-0.3.3.tar.gz"

    license("MIT")

    version("0.4.1", sha256="67119c2aee93be821f077193bd8534e296c05b38bd174d9c5a80c4aa31d1a4d3")
    version("0.3.3", sha256="076d1603b5281488285718ce1a5ce78cf1027fe1e76adf9c548caf83c519b988")

    depends_on("python@3.10:", type=("build", "run"), when="@0.4.1:")
    depends_on("py-setuptools", type="build")
    depends_on("py-six@1.6.1:", type=("build", "run"), when="@:0.3.4")

    # Python 3.10 removed the collections aliases used by these series classes.
    patch(
        "https://github.com/wireservice/leather/commit/5dd1d3cc82d426388c66db8e3761ca2bf99a3991.patch?full_index=1",
        sha256="8a461432d547f93bf44c774f519eb0b4fa76eff0d57541fb32a178aba7e6f96c",
        when="@0.3.3",
    )
