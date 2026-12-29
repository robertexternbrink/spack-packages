# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTransforms3d(PythonPackage):
    """Functions for 3D coordinate transformations."""

    homepage = "https://github.com/matthew-brett/transforms3d"
    pypi = "transforms3d/transforms3d-0.3.1.tar.gz"

    version("0.4.2", sha256="e8b5df30eaedbee556e81c6938e55aab5365894e47d0a17615d7db7fd2393680")
    version("0.3.1", sha256="404c7797c78aa461cb8043081901fc5517cef342d5ff56becd74a7967ba88d78")

    # pip silently replaces distutils with setuptools
    depends_on("py-setuptools", type="build")
    depends_on("py-versioneer+toml", when="@0.4.2:", type="build")
    depends_on("py-numpy@1.5.1:", type=("build", "run"))
    depends_on("python@3.6:", type=("build", "run"), when="@0.4.1:")
    depends_on("py-numpy@1.15:", type=("build", "run"), when="@0.4.1:")
