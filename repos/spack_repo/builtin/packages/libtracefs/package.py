# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Libtracefs(MesonPackage):
    """Library for interacting with the Linux kernel tracing filesystem."""

    homepage = "https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/about/"
    url = "https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/snapshot/libtracefs-1.8.4.tar.gz"

    license("LGPL-2.1-only")

    version(
        "1.8.4",
        sha256="441f66b411110ee629fcf0867163d5435d12f3c80eea3f7017fdfc64106eb233",
        url="https://github.com/rostedt/libtracefs/archive/85030efcf90a775f07453d7eab835681c0ad7187.tar.gz",
    )

    requires("platform=linux")

    depends_on("c", type="build")
    depends_on("meson@0.50:", type="build")
    depends_on("bison", type="build")
    depends_on("flex", type="build")
    depends_on("libtraceevent@1.8.1:")

    def meson_args(self):
        return ["-Ddoc=false", "-Dutest=false"]
