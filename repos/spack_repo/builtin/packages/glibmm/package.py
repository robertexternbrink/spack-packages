# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Glibmm(MesonPackage, AutotoolsPackage):
    """Glibmm is a C++ wrapper for the glib library."""

    homepage = "https://gitlab.gnome.org/GNOME/glibmm"
    url = "https://download-fallback.gnome.org/sources/glibmm/2.70/glibmm-2.70.0.tar.xz"

    license("LGPL-2.1-or-later")

    # version('2.70.0', sha256='8008fd8aeddcc867a3f97f113de625f6e96ef98cf7860379813a9c0feffdb520')
    build_system(
        conditional("meson", when="@2.66:"),
        conditional("autotools", when="@:2.65"),
        default="meson",
    )

    version(
        "2.90.0",
        sha256="e2efa45643f16b9fea2d6299f2f403d672eaeacddf0ff7f8094e1af9b0f5980b",
        url="https://download.gnome.org/sources/glibmm/2.90/glibmm-2.90.0.tar.xz",
    )
    # Pangomm 2.40 and 2.42 need the parallel glibmm-2.4 ABI.
    version(
        "2.66.10",
        sha256="2b61780203aed98e701d3ea57c8f353e7c8ada9706a79be782f6c5153dd035c0",
        url="https://download.gnome.org/sources/glibmm/2.66/glibmm-2.66.10.tar.xz",
    )
    version("2.19.3", sha256="23958368535c19188b1241c4615dcf1f35e80e0922a04236bb9247dcd8fe0a2b")
    version("2.16.0", sha256="99795b9c6e58e490df740a113408092bf47a928427cbf178d77c35adcb6a57a3")
    version("2.4.8", sha256="78b97bfa1d001cc7b398f76bf09005ba55b45ae20780b297947a1a71c4f07e1f")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("meson@0.60:", type="build", when="@2.66.8:2.66")
    depends_on("meson@0.62:", type="build", when="@2.90:")

    # The glibmm-2.4 ABI uses sigc++-2.0. Glibmm 2.68 switched to sigc++-3.0.
    depends_on("libsigcpp@:2.9", when="@:2.65")
    depends_on("libsigcpp@2.9.1:2.98", when="@2.66")
    depends_on("sigcpp@3:", when="@2.68:")
    depends_on("glib")
    depends_on("glib@2.61.2:", when="@2.66")
    depends_on("glib@2.89.4:", when="@2.90:")
    depends_on("m4", type=("build", "run"), when="build_system=meson")
    depends_on("perl", type=("build", "run"), when="build_system=meson")
    depends_on("pkgconfig", type="build")

    patch("guint16_cast.patch", when="@2.19.3")

    def url_for_version(self, version):
        """Handle glibmm's version-based custom URLs."""
        url = "https://ftp.acc.umu.se/pub/GNOME/sources/glibmm"
        ext = ".tar.gz" if version < Version("2.28.2") else ".tar.xz"
        return url + "/%s/glibmm-%s%s" % (version.up_to(2), version, ext)
