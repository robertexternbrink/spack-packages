# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyXvfbwrapper(PythonPackage):
    """run headless display inside X virtual framebuffer (Xvfb)"""

    pypi = "xvfbwrapper/xvfbwrapper-0.2.9.tar.gz"

    license("MIT")

    version("0.2.39", sha256="aecabf2231eeb91271e6a4b1dc9fd6c135cbac528f4150fb501a0df59a776a40")
    version("0.2.9", sha256="bcf4ae571941b40254faf7a73432dfc119ad21ce688f1fdec533067037ecfc24")

    depends_on("python@3.11:", type=("build", "run"), when="@0.2.37:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@0.2.11:")
    # Eventually add xvfb!
