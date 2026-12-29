# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEnumTools(PythonPackage):
    """Tools to expand Python's enum module."""

    homepage = "https://github.com/domdfcoding/enum_tools"
    pypi = "enum_tools/enum_tools-0.10.0.tar.gz"

    license("LGPL-3.0-or-later")

    version("0.13.0", sha256="0d13335e361d300dc0f8fd82c8cf9951417246f9676144f5ee1761eb690228eb")
    version("0.10.0", sha256="777dc3cfb4314780bb9ca2460b518be58c3f29e13bd77b33badead4c2c136976")

    depends_on("py-whey", type="build")
    depends_on("py-pygments@2.6.1:", type=("build", "run"))
    depends_on("py-typing-extensions@3.7.4.3:", type=("build", "run"))
    depends_on("python@3.7:", type=("build", "run"), when="@0.13.0:")
