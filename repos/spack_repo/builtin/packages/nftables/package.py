# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Nftables(AutotoolsPackage):
    """The nft tool and userspace library for the Linux nftables subsystem."""

    homepage = "https://netfilter.org/projects/nftables/"
    url = "https://netfilter.org/projects/nftables/files/nftables-1.1.7.tar.xz"

    license("GPL-2.0-only")

    version("1.1.7", sha256="a6fbf060d8d4fff001517a2b94f356bb4366bfbf0ba366366f9d27cc38caa58f")

    variant("json", default=False, description="Enable JSON commands and output")

    requires("platform=linux")
    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("gmp")
    depends_on("libedit")
    depends_on("libmnl@1.0.4:")
    depends_on("libnftnl@1.3.2:")
    depends_on("jansson", when="+json")

    sanity_check_is_file = ["sbin/nft", "share/man/man8/nft.8"]

    def configure_args(self):
        return self.with_or_without("json")
