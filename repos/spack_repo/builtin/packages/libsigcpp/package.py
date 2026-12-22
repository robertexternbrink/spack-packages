# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Libsigcpp(AutotoolsPackage, MesonPackage):
    """Libsigc++ is a C++ library for typesafe callbacks"""

    homepage = "https://libsigcplusplus.github.io/libsigcplusplus/index.html"
    url = "https://ftp.acc.umu.se/pub/GNOME/sources/libsigc++/2.99/libsigc++-2.99.12.tar.xz"
    list_url = "https://ftp.acc.umu.se/pub/GNOME/sources/libsigc++/"
    list_depth = 1

    license("LGPL-3.0-only", when="@:2.12.1,2.99:")
    license("LGPL-2.1-or-later", when="@2.12.2:2.98")

    # Stable tarballs since 2.10.4 omit configure. The older 2.99 series
    # predates that switch and still uses Autotools.
    build_system(
        conditional("autotools", when="@:2.10.3,2.99:"),
        conditional("meson", when="@2.10.4:2.98"),
        default="autotools",
    )

    version("2.99.12", sha256="d902ae277f5baf2d56025586e2153cc2f158472e382723c67f49049f7c6690a8")
    version("2.12.2", sha256="7d4cdf1e4332ebfee8085ad960075045e7763cb291b3ccf4744d7cbf08a22b75")
    version("2.9.3", sha256="0bf9b301ad6198c550986c51150a646df198e8d1d235270c16486b0dda30097f")
    version("2.1.1", sha256="7a2bd0b521544b31051c476205a0e74ace53771ec1a939bfec3c297b50c9fd78")
    version("2.0.3", sha256="6ee6d5f164d8a34da33d2251cdb348b4f5769bf993ed8a6d4055bd47562f94a2")

    depends_on("c", type="build", when="build_system=autotools")
    depends_on("cxx", type="build")  # generated

    depends_on("meson@0.60:", type="build", when="@2.12.2:2.98")
    depends_on("diffutils", type="build", when="build_system=autotools")
    depends_on("m4", when="@:2.9", type="build")

    def url_for_version(self, version):
        """Handle version-based custom URLs."""
        if Version("2.12.2") <= version < Version("2.99"):
            return f"https://github.com/libsigcplusplus/libsigcplusplus/releases/download/{version}/libsigc%2B%2B-{version}.tar.xz"

        url = "https://ftp.acc.umu.se/pub/GNOME/sources/libsigc++"
        ext = ".tar.gz" if version < Version("2.2.10") else ".tar.xz"
        return url + "/%s/libsigc++-%s%s" % (version.up_to(2), version, ext)

    def configure_args(self):
        return ["--enable-static"]
