# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Opencolorio(CMakePackage):
    """OpenColorIO (OCIO) is a complete color management solution geared towards motion
    picture production with an emphasis on visual effects and computer animation."""

    homepage = "https://opencolorio.readthedocs.io"
    git = "https://github.com/AcademySoftwareFoundation/OpenColorIO"
    url = (
        "https://github.com/AcademySoftwareFoundation/OpenColorIO/archive/refs/tags/v2.4.0.tar.gz"
    )
    license("BSD-3-Clause")

    version(
        "2.6.0",
        sha256="9271f4cb7751b465daf0e178323aef3f3fdf7595908ee4bb6442cceb73a24296",
        url="https://github.com/AcademySoftwareFoundation/OpenColorIO/releases/download/"
        "v2.6.0/OpenColorIO-2.6.0.tar.gz",
    )
    version("2.4.0", sha256="0ff3966b9214da0941b2b1cbdab3975a00a51fc6f3417fa860f98f5358f2c282")

    # Core dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.14:", type="build")
    depends_on("expat@2.2.8:")
    depends_on("yaml-cpp@0.6.3:")
    depends_on("imath@3.0.5:")
    depends_on("pystring@1.1.3:")

    with when("@2.6:"):
        depends_on("pkgconfig", type="build")
        depends_on("expat@2.6.0:")
        depends_on("yaml-cpp@0.8.0:")
        depends_on("imath@3.1.1:")
        depends_on("zlib-api@1.2.13:")
        depends_on("minizip-ng@4.0.5:")
        # The default command-line applications use Little CMS and OpenEXR.
        depends_on("lcms@2.2:")
        depends_on("openexr@3.2.0:")

    # Optional dependencies
    variant("lcms", default=False, description="Little CMS for ociobakelut")
    depends_on("lcms@2.2:", when="+lcms")

    variant("python", default=False, description="Build python bindings")
    extends("python", when="+python")
    depends_on("py-pybind11", when="+python", type=("build", "run"))
    depends_on("py-pybind11@2.9.2:", when="@2.6: +python", type=("build", "run"))

    def cmake_args(self):
        args = [self.define_from_variant("OCIO_BUILD_PYTHON", "python")]
        if self.spec.satisfies("@2.6:"):
            args.extend(
                [
                    self.define("OCIO_INSTALL_EXT_PACKAGES", "NONE"),
                    self.define("OCIO_BUILD_TESTS", self.run_tests),
                    self.define("OCIO_BUILD_GPU_TESTS", self.run_tests),
                ]
            )
        return args
