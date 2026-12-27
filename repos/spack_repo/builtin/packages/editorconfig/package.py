# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Editorconfig(CMakePackage):
    """
    EditorConfig helps maintain consistent coding styles for multiple
    developers working on the same project across various editors and IDEs.
    """

    homepage = "https://editorconfig.org/"
    url = "https://github.com/editorconfig/editorconfig-core-c/archive/refs/tags/v0.12.7.tar.gz"

    license("BSD-2-Clause", checked_by="taliaferro")

    version("0.12.11", sha256="9d8b420b56a969ea3cf784861c72d26fa0e158fa1494d732df2c8a1480d36a5c")
    version("0.12.7", sha256="f89d2e144fd67bdf0d7acfb2ac7618c6f087e1b3f2c3a707656b4180df422195")

    depends_on("c", type="build")  # generated
    depends_on("cmake@3.16.3:", type="build", when="@0.12.8:")
    depends_on("cmake@3.18.4:", type="build", when="@0.12.11:")

    depends_on("pcre2")
