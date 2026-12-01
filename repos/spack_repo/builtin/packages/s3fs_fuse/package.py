# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class S3fsFuse(AutotoolsPackage):
    """Mount Amazon S3 and S3-compatible buckets as FUSE filesystems."""

    homepage = "https://github.com/s3fs-fuse/s3fs-fuse"
    url = "https://github.com/s3fs-fuse/s3fs-fuse/archive/refs/tags/v1.97.tar.gz"

    maintainers("robertexternbrink")
    license("GPL-2.0-or-later")

    version("1.97", sha256="28413457cbf923b9b81e546caffabb8edd5c18f263e698ad86f564fd4b5b344d")

    requires("platform=linux", msg="s3fs-fuse is currently packaged for Linux")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("autoconf@2.69:", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("pkgconfig", type="build")

    depends_on("curl@7:")
    depends_on("libfuse@3:")
    depends_on("libxml2@2.6:")
    depends_on("openssl")

    def test_version(self):
        """Check that s3fs can run and report its version without a mount."""
        s3fs = Executable(self.prefix.bin.s3fs)
        output = s3fs("--version", output=str)
        assert f"File System V{self.spec.version}" in output
