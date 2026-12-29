# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGeomdl(PythonPackage):
    """Object-oriented pure Python B-Spline and NURBS library."""

    homepage = "https://pypi.org/project/geomdl"
    pypi = "geomdl/geomdl-5.3.1.tar.gz"

    license("MIT")

    version("5.5.1", sha256="8883bc3ccf41b1a6390ac69d980397b507135940f63d3b5277c8d4c55258cdb1")
    version("5.3.1", sha256="e81a31b4d5f111267b16045ba1d9539235a98b2cff5e4bad18f7ddcd4cb804c8")

    depends_on("py-setuptools@40.6.3:", type="build")
    depends_on("py-setuptools@77:", type="build", when="@5.5.1:")

    depends_on("py-setuptools-scm@8.0.1:", when="@5.5.1:", type="build")

    # For compiling geomdl.core module
    depends_on("py-cython@:2", when="@:5.5.0", type="build")
    depends_on("py-cython@3.1.0:", type="build", when="@5.5.1:")

    variant("viz", default=False, description="Add viz dependencies")

    depends_on("py-numpy@1.15.4:", type="run", when="+viz")
    depends_on("py-matplotlib@2.2.3:", type="run", when="+viz")
    depends_on("py-plotly", type="run", when="+viz")
    depends_on("python@3.11:", type=("build", "run"), when="@5.5.1:")
