# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Openimageio(CMakePackage):
    """Reading, writing, and processing images in a wide variety of file formats, using
    a format-agnostic API, aimed at VFX applications."""

    homepage = "https://openimageio.readthedocs.io"
    git = "https://github.com/AcademySoftwareFoundation/OpenImageIO"
    url = "https://github.com/AcademySoftwareFoundation/OpenImageIO/archive/refs/tags/v2.5.14.0.tar.gz"

    license("Apache-2.0")

    version("3.2.2.0", sha256="fa94876cfbd4c817deaba81ced8bad4af2956689faf4085f277b20197cd70b4e")
    version("2.5.15.0", sha256="7779ef2c3d03c5ed95e13ff292de85c3f8cee301cd46baad0d2dc83c93bfe85c")

    patch("prefer-shared-libdeflate.patch", when="@=3.2.2.0")

    depends_on("cxx", type="build")

    # Core dependencies
    depends_on("cmake@3.2.2:", type="build")
    depends_on("boost+atomic+filesystem+thread+chrono@1.53:", when="@:3.1")
    depends_on("libtiff@4.0:")
    depends_on("openexr@3.1:")
    depends_on("libpng@1.6:")

    with when("@3.2:"):
        depends_on("c", type="build")
        depends_on("cmake@3.23:", type="build")
        depends_on("fmt@9:")
        depends_on("imath@3.1:")
        depends_on("libjpeg-turbo@2.1:")
        depends_on("libtiff@4.1:")
        depends_on("opencolorio@2.3:2.9")
        depends_on("robin-map@1.3:")
        depends_on("zlib-api@1.2.7:")
        depends_on("py-pybind11@2.7:", when="+python", type=("build", "run"))

    # Optional dependencies
    variant("ffmpeg", default=False, description="Support video frames")
    depends_on("ffmpeg", when="+ffmpeg")

    variant("jpeg2k", default=False, description="Support for JPEG2000 format")
    depends_on("openjpeg", when="+jpeg2k")

    variant("python", default=False, description="Build python bindings")
    extends("python", when="+python")
    depends_on("py-numpy", when="+python", type=("build", "run"))
    depends_on("py-pybind11", when="+python", type=("build", "run"))

    variant("qt", default=False, description="Build qt viewer")
    depends_on("qt@5.6.0:+opengl", when="+qt")

    variant(
        "ocio", default=False, when="@:3.1", description="Support OpenColorIO color management"
    )
    variant("ocio", default=True, when="@3.2:", description="Support OpenColorIO color management")
    depends_on("opencolorio@2.2:", when="@:3.1 +ocio")
    conflicts("~ocio", when="@3.2:", msg="OpenImageIO 3.2 requires OpenColorIO")

    def url_for_version(self, version):
        if version >= Version("2"):
            return super().url_for_version(version)
        return f"https://github.com/AcademySoftwareFoundation/OpenImageIO/archive/refs/tags/Release-{version}.tar.gz"

    def cmake_args(self):
        args = ["-DUSE_FFMPEG={0}".format("ON" if "+ffmpeg" in self.spec else "OFF")]
        args += ["-DUSE_OPENJPEG={0}".format("ON" if "+jpeg2k" in self.spec else "OFF")]
        args += ["-DUSE_PYTHON={0}".format("ON" if "+python" in self.spec else "OFF")]
        args += ["-DUSE_QT={0}".format("ON" if "+qt" in self.spec else "OFF")]
        if self.spec.satisfies("@3.2: +python"):
            args.append(self.define("OIIO_PYTHON_BINDINGS_BACKEND", "pybind11"))
        return args
