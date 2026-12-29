# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyenchant(PythonPackage):
    """Sphinx Documentation Generator."""

    homepage = "https://pyenchant.github.io/pyenchant/"
    pypi = "pyenchant/pyenchant-3.2.2.tar.gz"
    git = "https://github.com/pyenchant/pyenchant.git"

    license("LGPL-2.1")

    version("3.3.0", sha256="825288246b5debc9436f91967650974ef0d5636458502619e322c476f1283891")
    version("3.2.2", sha256="1cf830c6614362a78aab78d50eaf7c6c93831369c52e1bb64ffae1df0341e637")

    depends_on("enchant")
    depends_on("python@3.5:")
    depends_on("python@3.9:", type=("build", "run"), when="@3.3.0:")
    depends_on("py-setuptools")
