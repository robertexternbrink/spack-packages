# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAgateExcel(PythonPackage):
    """agate-excel adds read support for Excel files (xls and xlsx) to
    agate."""

    homepage = "https://agate-excel.readthedocs.io/en/latest/"
    pypi = "agate-excel/agate-excel-0.2.3.tar.gz"

    license("MIT")

    version(
        "0.4.3",
        sha256="c510b3cec7d679e254a257cae852b67191286b31d55165d8116d5802afbc92fc",
        url="https://files.pythonhosted.org/packages/source/a/agate-excel/agate_excel-0.4.3.tar.gz",
    )
    version("0.2.3", sha256="8f255ef2c87c436b7132049e1dd86c8e08bf82d8c773aea86f3069b461a17d52")

    depends_on("python@3.10:", type=("build", "run"), when="@0.4.2:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@61:", type="build", when="@0.4.3:")

    depends_on("py-agate@1.5.0:", type=("build", "run"))
    depends_on("py-olefile", type=("build", "run"), when="@0.2.4:")
    depends_on("py-openpyxl@2.3.0:", type=("build", "run"))
    depends_on("py-six", type=("build", "run"), when="@:0.2")
    depends_on("py-xlrd@0.9.4:", type=("build", "run"))
