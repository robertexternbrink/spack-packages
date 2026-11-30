# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libapparmor(AutotoolsPackage):
    """Userspace library for applications that interact with Linux AppArmor."""

    homepage = "https://apparmor.dev/"
    url = "https://gitlab.com/apparmor/apparmor/-/archive/v4.1.8/apparmor-v4.1.8.tar.gz"

    license("LGPL-2.1-only")

    version("4.1.8", sha256="00f0434405f72b2a624587a92e56fd5e350af91077603b372706469f7c5e9757")

    requires("platform=linux", msg="AppArmor is only available on Linux")

    with default_args(type="build"):
        depends_on("c")
        depends_on("cxx")
        depends_on("autoconf")
        depends_on("autoconf-archive")
        depends_on("automake")
        depends_on("bison")
        depends_on("flex")
        depends_on("libtool")
        depends_on("m4")
        depends_on("perl")
        depends_on("pkgconfig")
        depends_on("sed")

    depends_on("dejagnu", type="test")

    @property
    def configure_directory(self):
        return join_path(self.stage.source_path, "libraries", "libapparmor")

    def autoreconf(self, spec, prefix):
        with working_dir(self.configure_directory):
            which("sh", required=True)("./autogen.sh")
