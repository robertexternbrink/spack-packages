# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kdoctools(CMakePackage):
    """KDE Frameworks utilities for building DocBook documentation."""

    homepage = "https://invent.kde.org/frameworks/kdoctools"
    url = "https://download.kde.org/stable/frameworks/6.33/kdoctools-6.33.0.tar.xz"

    license("GPL-2.0-or-later AND LGPL-2.1-only AND LGPL-2.1-or-later")

    version("6.33.0", sha256="ef36b2a0ab0f158f8311d45f89dccc0b68db69295857044711cc6c3c9ebf2d73")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.30:", type="build")
    depends_on("extra-cmake-modules@6.33:", type="build")
    depends_on("gettext", type="build")
    depends_on("perl", type="build")
    depends_on("perl-uri", type="build")
    depends_on("docbook-xml@4.5", type=("build", "run"))
    depends_on("docbook-xsl", type=("build", "run"))
    depends_on("karchive@6.33:")
    depends_on("ki18n@6.33:")
    depends_on("libxml2")
    depends_on("libxslt")
    depends_on("qt-base@6.10:")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/kdoctools-{version}.tar.xz"

    def cmake_args(self):
        return [
            self.define("KDE_INSTALL_LIBDIR", "lib"),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("PERL_EXECUTABLE", self.spec["perl"].command.path),
            self.define("DocBookXML4_DTD_DIR", self.spec["docbook-xml"].prefix),
            self.define("DocBookXSL_DIR", self.spec["docbook-xsl"].prefix),
        ]
