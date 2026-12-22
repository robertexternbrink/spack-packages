# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Libselinux(MakefilePackage):
    """Userspace library and tools for interacting with SELinux on Linux."""

    homepage = "https://github.com/SELinuxProject/selinux"
    url = "https://github.com/SELinuxProject/selinux/releases/download/v3.12.1/libselinux-3.12.1.tar.gz"

    license("Public-Domain")

    version("3.12.1", sha256="a486a071e7bac9034a0c406d7b50940b2f7f51ebea95a875fbed8a18ac1c1adc")

    requires("platform=linux")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("libsepol")
    depends_on("pcre2")

    def setup_build_environment(self, env):
        env.set("PREFIX", self.prefix)
        env.set("SHLIBDIR", self.prefix.lib)
        # The C targets otherwise query the version of the optional Python interpreter.
        env.set("PYPREFIX", "")
