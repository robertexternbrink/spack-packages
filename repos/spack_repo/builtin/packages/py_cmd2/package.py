# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCmd2(PythonPackage):
    """Build interactive, scriptable command-line applications in Python."""

    homepage = "https://github.com/python-cmd2/cmd2"
    pypi = "cmd2/cmd2-4.4.3.tar.gz"

    license("MIT")

    version("4.4.3", sha256="6153a28f9b019f31c8fc784b18489edade5852609c913cf5fa36d179bd581a63")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-build@1.3.0:", type="build")
    depends_on("py-setuptools@80.8.0:", type="build")
    depends_on("py-setuptools-scm@9.2.1:", type="build")
    depends_on("py-prompt-toolkit@3.0.53:", type=("build", "run"))
    depends_on("py-pyperclip@1.8.2:", type=("build", "run"))
    depends_on("py-rich@15.0.0:", type=("build", "run"))
    depends_on("py-rich-argparse@1.7.2:", type=("build", "run"))
