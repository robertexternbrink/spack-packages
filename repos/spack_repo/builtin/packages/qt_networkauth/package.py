# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.packages.qt_base.package import QtPackage

from spack.package import *


class QtNetworkauth(QtPackage):
    """Qt APIs for authorization using OAuth and OpenID Connect."""

    homepage = "https://doc.qt.io/qt-6/qtnetworkauth-index.html"
    license("LicenseRef-Qt-Commercial OR GPL-3.0-only")

    version(
        "6.12.1",
        sha256="796fce05afe25a7100e74192567f90ac08f677a02abedbfd436b52efdaed7487",
        url="https://download.qt.io/official_releases/qt/6.12/6.12.1/submodules/"
        "qtnetworkauth-everywhere-src-6.12.1.tar.xz",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("qt-base@=6.12.1+network")
