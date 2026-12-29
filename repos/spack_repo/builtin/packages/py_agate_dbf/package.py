# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAgateDbf(PythonPackage):
    """agate-dbf adds read support for dbf files to agate."""

    homepage = "https://agate-dbf.readthedocs.io/en/latest/"
    pypi = "agate-dbf/agate-dbf-0.2.1.tar.gz"

    license("MIT")

    version(
        "0.2.4",
        sha256="6554828b10048a76dbb5bc4eff8911e059ea2b47155b7a89351e382915ca16fc",
        url="https://files.pythonhosted.org/packages/source/a/agate-dbf/agate_dbf-0.2.4.tar.gz",
    )
    version("0.2.2", sha256="589682b78c5c03f2dc8511e6e3edb659fb7336cd118e248896bb0b44c2f1917b")
    version("0.2.1", sha256="00c93c498ec9a04cc587bf63dd7340e67e2541f0df4c9a7259d7cb3dd4ce372f")

    depends_on("python@3.10:", type=("build", "run"), when="@0.2.4:")
    depends_on("py-setuptools", type="build")
    depends_on("py-agate@1.5.0:", type=("build", "run"))
    depends_on("py-dbfread@2.0.5:", type=("build", "run"))
