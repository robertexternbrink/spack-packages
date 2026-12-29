# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUs(PythonPackage):
    """US state meta information and other fun stuff."""

    pypi = "us/us-1.0.0.tar.gz"

    license("BSD-3-Clause")

    version("4.0.0", sha256="7dd4c4e603c9427b72d7e07be700d8f643bdcd7f5195a12bc639f1b7e38e7496")
    version("1.0.0", sha256="09dc9ba763e2e4399e6a042104f3e415a7de6bfa4df6f557b4f19e3ba9a22fda")

    depends_on("python@3.8:", type=("build", "run"), when="@3.2:")
    depends_on("py-setuptools", type="build")
    depends_on("py-jellyfish@0.5.6", type=("build", "run"), when="@1")
    depends_on("py-jellyfish", type=("build", "run"), when="@3.2:")
