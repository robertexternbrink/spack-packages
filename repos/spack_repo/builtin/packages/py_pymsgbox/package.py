# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPymsgbox(PythonPackage):
    """A simple, cross-platform, pure Python module for
    JavaScript-like message boxes."""

    homepage = "https://github.com/asweigart/pymsgbox"
    pypi = "PyMsgBox/PyMsgBox-1.0.9.tar.gz"

    version(
        "2.0.1",
        sha256="98d055c49a511dcc10fa08c3043e7102d468f5e4b3a83c6d3c61df722c7d798d",
        url="https://files.pythonhosted.org/packages/source/P/PyMsgBox/pymsgbox-2.0.1.tar.gz",
    )
    version("1.0.9", sha256="2194227de8bff7a3d6da541848705a155dcbb2a06ee120d9f280a1d7f51263ff")

    depends_on("python@3.4:", type=("build", "run"), when="@2:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@42:", type="build", when="@2:")
