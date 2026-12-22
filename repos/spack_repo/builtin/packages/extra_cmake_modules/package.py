# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class ExtraCmakeModules(CMakePackage):
    """Extra modules and scripts for CMake, including KDE Frameworks build utilities."""

    homepage = "https://api.kde.org/ecm/"
    url = "https://download.kde.org/stable/frameworks/6.33/extra-cmake-modules-6.33.0.tar.xz"

    license("BSD-3-Clause AND BSD-2-Clause AND MIT")

    version("6.33.0", sha256="fac715dbed88a9faa8ca0c43d7c2fc83d748707a5038178c472ed469cef6fd12")

    depends_on("cmake@3.30:", type="build")
    depends_on("c", type="test")
    depends_on("cxx", type="test")

    def url_for_version(self, version):
        series = version.up_to(2)
        return f"https://download.kde.org/stable/frameworks/{series}/extra-cmake-modules-{version}.tar.xz"

    def patch(self):
        # Before building Python wheels, ECM checks whether the Python
        # module 'build' is available. However, the check uses Python's
        # -E flag, which ignores PYTHONPATH and prevents Python from
        # finding the py-build package provided by Spack.
        # Remove -E from the check, matching the subsequent wheel build.
        filter_file("-Esc ", "-sc ", "modules/ECMGeneratePythonBindings.cmake", string=True)

    def cmake_args(self):
        return [
            self.define("BUILD_DOC", False),
            self.define("BUILD_TESTING", self.run_tests),
        ]
