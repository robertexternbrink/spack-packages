# Copyright Spack Project Developers. See COPYRIGHT file for details.args
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Gimp(AutotoolsPackage, MesonPackage):
    """GIMP is a cross-platform image editor available for GNU/Linux,
    macOS, Windows and more operating systems. It is free software,
    you can change its source code and distribute your changes.

    Whether you are a graphic designer, photographer, illustrator, or
    scientist, GIMP provides you with sophisticated tools to get your job
    done. You can further enhance your productivity with GIMP thanks to
    many customization options and 3rd party plugins."""

    homepage = "https://www.gimp.org"
    url = "https://download.gimp.org/gimp/v2.10/gimp-2.10.32.tar.bz2"

    maintainers("benkirk")

    conflicts("platform=darwin", msg="spack/GIMP currently requires Linux")
    conflicts("platform=windows", msg="spack/GIMP currently requires Linux")

    license("GPL-3.0-or-later")

    version("3.2.8", sha256="16a2696cadc9e03a2ef97ccb895e062f654cb2b8211fb57074db85f26646c847")
    version("2.10.38", sha256="50a845eec11c8831fe8661707950f5b8446e35f30edfb9acf98f85c1133f856e")

    build_system(
        conditional("autotools", when="@:2"),
        conditional("meson", when="@3:"),
        default="meson",
    )

    variant("doc", default=True, description="Build the developer documentation")
    variant("ghostscript", default=True, description="Build with ghostscript support")
    variant("jpegxl", default=True, description="Build with JPEG XL image format support")
    # variant(
    #     "libheif",
    #     default=False,
    #     description="Build with the libheif HEIF and AVIF file format decoder and encoder."
    # )
    variant(
        "libmng", default=True, description="Build with Multiple-Image Network Graphics support"
    )
    variant(
        "libwmf",
        default=True,
        description="Build with libwmf Windows Windows Metafile Format (WMF) support",
    )
    variant("libxpm", default=True, description="Build with libxpm support")
    variant("webp", default=True, description="Build with WebP support")
    # variant("python",      default=False, description="Build with Python bindings")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    # ref. https://www.gimp.org/source/
    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("babl")
    depends_on("fontconfig@2.12.4:")
    depends_on("gegl")
    depends_on("gexiv2")
    depends_on("ghostscript+gtk", when="+ghostscript")
    depends_on("glib")
    depends_on("glib-networking")
    depends_on("gtk-doc", when="@:2 +doc")
    depends_on("gtkplus@2.24.32:")
    depends_on("intltool", when="@:2")
    depends_on("jpeg")
    depends_on("libexif")
    # depends_on("libheif+libde265", when="+libheif")
    depends_on("libjxl", when="+jpegxl")
    depends_on("libmng", when="+libmng")
    depends_on("libmypaint@1.4", when="@:2")
    depends_on("libpng")
    depends_on("librsvg")
    depends_on("libtiff")
    depends_on("libwmf", when="+libwmf")
    depends_on("libwebp+libwebpmux+libwebpdemux+libwebpdecoder+gif+jpeg+png+tiff", when="+webp")
    depends_on("libxcursor")
    depends_on("libxpm", when="+libxpm")
    depends_on("mypaint-brushes@1.3", when="@:2")
    depends_on("openexr")
    depends_on("openjpeg")
    # depends_on("python@3.6:", when="+python") # coming in 2.99
    depends_on("pango@1.29.4:")
    depends_on("poppler+glib")
    depends_on("poppler-data@0.4.7:")
    depends_on("zlib-api")

    with when("@3:"):
        depends_on("meson@0.61:", type="build")
        depends_on("libxslt", type="build")
        depends_on("perl", type="build")
        depends_on("python@3.6:", type=("build", "run"))
        depends_on("py-gi-docgen", when="+doc", type="build")
        depends_on("py-pygobject", type=("build", "run"))
        depends_on("py-pycairo", type=("build", "run"))
        depends_on("appstream@0.16.1:")
        depends_on("atk@2.4:")
        depends_on("babl@0.1.118:")
        depends_on("bzip2")
        depends_on("cairo@1.14:+X+pdf")
        depends_on("exiv2@0.27.4:")
        depends_on("freetype@2.1.7:")
        depends_on("fribidi@1.0.8:")
        depends_on("gdk-pixbuf@2.32:")
        depends_on("gegl@0.4.66:")
        depends_on("gexiv2@0.14")
        depends_on("glib@2.70:")
        depends_on("gobject-introspection")
        depends_on("gtkplus@3.24:")
        depends_on("harfbuzz@2.8.2:")
        depends_on("json-glib@1.2.6:")
        depends_on("lcms@2.8:")
        depends_on("libarchive")
        depends_on("libjxl@0.7:", when="+jpegxl")
        depends_on("libmypaint@1.5:")
        depends_on("libpng@1.6.25:")
        depends_on("librsvg@2.40.6:")
        depends_on("libtiff@4:")
        depends_on("libwebp@0.6:", when="+webp")
        depends_on("libwmf@0.2.8:", when="+libwmf")
        depends_on("libx11")
        depends_on("libxext")
        depends_on("libxfixes")
        depends_on("libxmu")
        depends_on("mypaint-brushes@2:")
        depends_on("openexr@1.6.1:")
        depends_on("openjpeg@2.1:")
        depends_on("pango@1.50:")
        depends_on("poppler@0.69:+glib")
        depends_on("poppler-data@0.4.9:")
        depends_on("shared-mime-info", type=("build", "run"))
        depends_on("xz@5:")

    def url_for_version(self, version):
        extension = "xz" if version >= Version("3") else "bz2"
        return f"https://download.gimp.org/gimp/v{version.up_to(2)}/gimp-{version}.tar.{extension}"

    def configure_args(self):
        args = [
            "--disable-python",
            "--without-webkit",
            "GIO_USE_TLS=gnutls",
            "GIO_EXTRA_MODULES={0}/lib/gio/modules".format(self.spec["glib-networking"].prefix),
        ]
        if self.spec.satisfies("+libxpm"):
            args.append("--with-libxpm={0}".format(self.spec["libxpm"].prefix))
        return args

    def meson_args(self):
        features = {
            "gi-docgen": "doc",
            "ghostscript": "ghostscript",
            "jpeg-xl": "jpegxl",
            "mng": "libmng",
            "wmf": "libwmf",
            "xpm": "libxpm",
            "webp": "webp",
        }
        return [
            f"-D{option}={'enabled' if self.spec.satisfies('+' + variant) else 'disabled'}"
            for option, variant in features.items()
        ]

    @when("@3:")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        mime_info = self.spec["shared-mime-info"].prefix
        env.prepend_path("PKG_CONFIG_PATH", mime_info.share.pkgconfig)
        env.prepend_path("XDG_DATA_DIRS", self.spec["gexiv2"].prefix.share)
        env.set("XDG_DATA_HOME", self.stage.path)
        self.setup_run_environment(env)

    @when("@3:")
    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("GIO_EXTRA_MODULES", self.spec["glib-networking"].prefix.lib.gio.modules)
        # Python plug-ins load the GIMP libraries and dependencies named by their typelibs.
        env.prepend_path("GI_TYPELIB_PATH", self.prefix.lib.join("girepository-1.0"))
        env.prepend_path("LD_LIBRARY_PATH", self.prefix.lib)
        for dependency in ("babl", "gegl", "gexiv2"):
            library = self.spec[dependency].prefix.lib
            env.prepend_path("GI_TYPELIB_PATH", library.join("girepository-1.0"))
            env.prepend_path("LD_LIBRARY_PATH", library)

    def check(self):
        """All build time checks open windows in the X server, don't do that"""
        pass
