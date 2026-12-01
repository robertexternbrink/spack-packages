# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import generic
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Kdiff3(CMakePackage, Package):
    """Compare and merge 2 or 3 files or directories."""

    homepage = "https://apps.kde.org/kdiff3/"
    url = "https://download.kde.org/stable/kdiff3/kdiff3-1.12.6.tar.xz"

    license("GPL-2.0-or-later")

    version("1.12.6", sha256="edeaa2313cb74b650958d24cd98b300b73173ac8a9c87067de62babf02baa37c")
    version(
        "0.9.98",
        sha256="802c1ababa02b403a5dca15955c01592997116a24909745016931537210fd668",
        url="https://downloads.sourceforge.net/project/kdiff3/kdiff3/0.9.98/kdiff3-0.9.98.tar.gz",
    )

    build_system(
        conditional("cmake", when="@1.12.6:"),
        conditional("generic", when="@:0.9.98"),
        default="cmake",
    )

    variant("doc", default=True, description="Build the KDE handbook", when="@1.12.6:")

    depends_on("cxx", type="build")
    depends_on("qt@:4,5.2.0:", when="@:0.9.98")

    depends_on("c", type="build", when="@1.12.6:")
    depends_on("cmake@3.22:", type="build", when="@1.12.6:")
    depends_on("extra-cmake-modules@6.2:", type="build", when="@1.12.6:")
    depends_on("boost@1.82:", type="build", when="@1.12.6:")
    depends_on("icu4c@70:", when="@1.12.6:")
    depends_on("qt-base@6.6: +gui +widgets", when="@1.12.6:")
    depends_on("kconfig@6.2:", when="@1.12.6:")
    depends_on("kcoreaddons@6.2:", when="@1.12.6:")
    depends_on("kcrash@6.2:", when="@1.12.6:")
    depends_on("ki18n@6.2:", when="@1.12.6:")
    depends_on("kio@6.2:", when="@1.12.6:")
    depends_on("kwidgetsaddons@6.2:", when="@1.12.6:")
    depends_on("kxmlgui@6.2:", when="@1.12.6:")
    depends_on("kdoctools@6.2:", type="build", when="@1.12.6: +doc")

    def cmake_args(self):
        return [
            self.define("BUILD_autotests", self.run_tests),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_KF6DocTools", "~doc" in self.spec),
        ]


class GenericBuilder(generic.GenericBuilder):
    def install(self, pkg, spec, prefix):
        # make is done inside
        configure("qt4")

        # there is no make install, bummer...
        mkdirp(prefix.bin)
        install(join_path(pkg.stage.source_path, "releaseQt", "kdiff3"), prefix.bin)
