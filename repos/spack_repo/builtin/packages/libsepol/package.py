# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Libsepol(MakefilePackage):
    """SELinux library and tools for manipulating binary security policies."""

    homepage = "https://github.com/SELinuxProject/selinux"
    url = "https://github.com/SELinuxProject/selinux/releases/download/v3.12.1/libsepol-3.12.1.tar.gz"

    license("LGPL-2.1-or-later")

    version("3.12.1", sha256="cbbbf484ae5f1f8c7ece2b044bf0122e9502684eb4a061f52a8ca2b49e402e63")

    depends_on("c", type="build")
    depends_on("flex", type="build")
    depends_on("coreutils+gprefix", type="build", when="platform=darwin")

    def setup_build_environment(self, env):
        env.set("PREFIX", self.prefix)
        env.set("SHLIBDIR", self.prefix.lib)
