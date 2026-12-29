# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUcMicroPy(PythonPackage):
    """Micro subset of unicode data files for linkify-it-py projects."""

    homepage = "https://github.com/tsutsu3/uc.micro-py"
    pypi = "uc-micro-py/uc-micro-py-1.0.2.tar.gz"

    license("MIT")

    version(
        "2.0.0",
        sha256="c53691e495c8db60e16ffc4861a35469b0ba0821fe409a8a7a0a71864d33a811",
        url="https://files.pythonhosted.org/packages/source/u/uc-micro-py/uc_micro_py-2.0.0.tar.gz",
    )
    version("1.0.3", sha256="d321b92cff673ec58027c04015fcaa8bb1e005478643ff4a500882eaab88c48a")
    version("1.0.2", sha256="30ae2ac9c49f39ac6dce743bd187fcd2b574b16ca095fa74cd9396795c954c54")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@2.0.0:")
    depends_on("py-setuptools", type="build")
