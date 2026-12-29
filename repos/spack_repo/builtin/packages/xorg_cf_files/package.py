# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class XorgCfFiles(AutotoolsPackage, MesonPackage, XorgPackage):
    """The xorg-cf-files package contains the data files for the imake utility,
    defining the known settings for a wide variety of platforms (many of which
    have not been verified or tested in over a decade), and for many of the
    libraries formerly delivered in the X.Org monolithic releases."""

    homepage = "https://gitlab.freedesktop.org/xorg/util/cf"
    xorg_mirror_path = "util/xorg-cf-files-1.0.6.tar.gz"

    license("custom")

    build_system(
        conditional("autotools", when="@:1.0.8"),
        conditional("meson", when="@1.0.9:"),
        default="meson",
    )

    version(
        "1.0.9",
        sha256="07716eb1fe1fd1f8a1d6588457db0101cae70cb896d49dc65978c97b148ce976",
        url="https://www.x.org/archive/individual/util/xorg-cf-files-1.0.9.tar.xz",
    )
    version("1.0.8", sha256="c6f1c9ffce96278a9d7c72d081e508d81c219dec69ae0dbaf8ae88f4bc9ef977")
    version("1.0.6", sha256="6d56094e5d1a6c7d7a9576ac3a0fc2c042344509ea900d59f4b23df668b96c7a")

    depends_on("pkgconfig", type="build")
    depends_on("meson@0.60:", type="build", when="@1.0.9:")
