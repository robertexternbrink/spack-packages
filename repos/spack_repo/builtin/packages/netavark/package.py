# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Netavark(MakefilePackage):
    """The container network backend used by Podman."""

    homepage = "https://github.com/containers/netavark"
    url = "https://github.com/containers/netavark/archive/refs/tags/v2.1.0.tar.gz"

    license("Apache-2.0")

    version("2.1.0", sha256="96677048168ddd1abe313e4c2e17f1cace72b60ee1bac8ca12a4bd7dfcadfbbb")

    resource(
        name="cargo-vendor",
        url="https://github.com/containers/netavark/releases/download/v2.1.0/"
        "netavark-v2.1.0-vendor.tar.gz",
        sha256="532779573b7f4c2606e43f8471132bb9072417feed9ee06a4e309cf3fa066ab8",
        placement="vendor",
        when="@2.1.0",
    )

    requires("platform=linux")
    depends_on("c", type="build")
    depends_on("go-md2man", type="build")
    depends_on("protobuf", type="build")
    depends_on("rust@1.88:", type="build")
    depends_on("aardvark-dns@2.0:", type="run")
    depends_on("nftables+json", type="run")

    build_targets = ["all", "CARGO=cargo --offline --locked"]
    sanity_check_is_file = ["libexec/podman/netavark", "share/man/man1/netavark.1"]

    def setup_build_environment(self, env):
        env.set("PROTOC", self.spec["protobuf"].prefix.bin.protoc)
        env.set("NETAVARK_NFT_BINARY", self.spec["nftables"].prefix.sbin.nft)
        env.set(
            "NETAVARK_AARDVARK_BINARY",
            join_path(self.spec["aardvark-dns"].prefix.libexec, "podman", "aardvark-dns"),
        )

    def edit(self, spec, prefix):
        mkdirp(".cargo")
        with open(join_path(".cargo", "config.toml"), "w", encoding="utf-8") as config:
            config.write(
                '[source.crates-io]\nreplace-with = "vendored-sources"\n\n'
                '[source.vendored-sources]\ndirectory = "vendor"\n'
            )

        # Use the packaged helpers even when Netavark is invoked without a loaded module.
        filter_file(
            '"/usr/libexec/podman/aardvark-dns"',
            'env!("NETAVARK_AARDVARK_BINARY")',
            "src/main.rs",
            string=True,
        )
        filter_file(
            'const TABLENAME: &str = "netavark";',
            'const NFT_PROGRAM: Option<&str> = Some(env!("NETAVARK_NFT_BINARY"));\n'
            'const TABLENAME: &str = "netavark";',
            "src/firewall/nft.rs",
            string=True,
        )
        filter_file(
            "helper::apply_ruleset(&rules)",
            "helper::apply_ruleset_with_args(&rules, NFT_PROGRAM, helper::DEFAULT_ARGS)",
            "src/firewall/nft.rs",
            string=True,
        )
        filter_file(
            "helper::get_current_ruleset_with_args(None::<&str>,",
            "helper::get_current_ruleset_with_args(NFT_PROGRAM,",
            "src/firewall/nft.rs",
            string=True,
        )

    def install(self, spec, prefix):
        make("install", f"PREFIX={prefix}")
