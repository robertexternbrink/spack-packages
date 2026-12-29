# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyReadchar(PythonPackage):
    """Library to easily read single chars and key strokes."""

    homepage = "https://github.com/magmax/python-readchar"
    pypi = "readchar/readchar-4.0.5.tar.gz"

    license("MIT")

    version("4.2.2", sha256="e3b270fe16fc90c50ac79107700330a133dd4c63d22939f5b03b4f24564d5dd8")
    version("4.0.5", sha256="08a456c2d7c1888cde3f4688b542621b676eb38cd6cfed7eb6cb2e2905ddc826")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.8:", type=("build", "run"), when="@4.0.6:")
    depends_on("py-setuptools@41:", type=("build", "run"), when="@:4.0")
    depends_on("py-setuptools@61:", type="build", when="@4.1:")
