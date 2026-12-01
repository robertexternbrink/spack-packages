# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPymetis(PythonPackage):
    """Python bindings for METIS graph and mesh partitioning routines."""

    homepage = "https://documen.tician.de/pymetis/"
    pypi = "pymetis/pymetis-2025.2.2.tar.gz"

    maintainers("robertexternbrink")

    license("MIT AND Apache-2.0")

    version("2025.2.2", sha256="79c6d56c30c6f3df7cc755617cbadcfc252a175ce4e5a59982edad0f1ab71c99")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("python@3.10:", type=("build", "link", "run"))
    depends_on("meson@1:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("py-meson-python@0.18:", type="build")
    depends_on("py-pybind11@3:", type="build")
    # Match the index and real type widths of PyMetis's bundled METIS.
    depends_on("metis@5+int64~real64+shared")
    depends_on("py-typing-extensions@4.5:", type=("build", "run"))

    def config_settings(self, spec, prefix):
        return {"setup-args": {"-Duse-shipped-metis": False}}
