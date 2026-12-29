# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNbstripout(PythonPackage):
    """Strips outputs from Jupyter and IPython notebooks."""

    homepage = "https://github.com/kynan/nbstripout"
    pypi = "nbstripout/nbstripout-0.6.1.tar.gz"

    license("MIT")

    version("0.9.2", sha256="77ca8ddefd1f41d8d9560d79576b1e1a34b203cefd89a98574c6f0725edf160f")
    version("0.8.1", sha256="eaac8b6b4e729e8dfe1e5df2c0f8ba44abc5a17a65448f0480141f80be230bb1")
    version("0.6.1", sha256="9065bcdd1488b386e4f3c081ffc1d48f4513a2f8d8bf4d0d9a28208c5dafe9d3")

    depends_on("python@3.10:", type=("build", "run"), when="@0.9:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@0.9:")
    depends_on("py-nbformat", type=("build", "run"))
