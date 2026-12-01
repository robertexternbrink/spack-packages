# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import platform

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class ShaderSlang(Package):
    """The Slang shader language compiler and its command-line tools."""

    homepage = "https://shader-slang.org/"

    license("Apache-2.0 WITH LLVM-exception")

    linux_archives = {
        "x86_64": (
            "glibc-2.27",
            "427d9985aac9e88912429bf9e7c1a3543bf35a61aaa855c890eeb96920175e0c",
        ),
        "aarch64": (
            "glibc-2.28",
            "ebbc011a210f16902c180ef82f94b3e5b52ea0c80d7827a8a830961be3aafa3c",
        ),
    }
    machine = platform.machine().lower()
    if platform.system() == "Linux" and machine in linux_archives:
        abi, checksum = linux_archives[machine]
        version(
            "2026.14.1",
            sha256=checksum,
            url=f"https://github.com/shader-slang/slang/releases/download/v2026.14.1/slang-2026.14.1-linux-{machine}-{abi}.tar.gz",
        )

    depends_on("gcc-runtime@11:", type=("link", "run"), when="platform=linux")
    depends_on("patchelf@0.14:", type="build", when="platform=linux")

    def install(self, spec, prefix):
        install_tree(".", prefix)
        runtime = spec["gcc-runtime"].prefix.lib
        patchelf = Executable(spec["patchelf"].prefix.bin.patchelf)
        for path in find(prefix, ["slangc", "slangd", "slangi", "libslang*.so*"]):
            if not os.path.islink(path):
                patchelf("--add-rpath", runtime, path)
