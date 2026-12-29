# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyClipboard(PythonPackage):
    """A cross platform clipboard operation library of Python."""

    homepage = "https://github.com/terryyin/clipboard"
    pypi = "clipboard/clipboard-0.0.4.tar.gz"

    license("MIT")

    version("1.0.0", sha256="5c3c8528d67a4c52b3bf63fb1ff66a929184895154db3c550326726af6f8ff8d")
    version("0.0.4", sha256="a72a78e9c9bf68da1c3f29ee022417d13ec9e3824b511559fd2b702b1dd5b817")

    depends_on("python@3.10:", type=("build", "run"), when="@0.0.5:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@0.0.5:")
    depends_on("py-pyperclip@1.3:", type=("build", "run"))
    depends_on("py-pyperclip@1.8.2:", type=("build", "run"), when="@0.0.5:")
    depends_on("py-pyperclip@:1", type=("build", "run"), when="@0.0.5:")
