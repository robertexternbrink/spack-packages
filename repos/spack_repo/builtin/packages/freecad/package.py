# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Freecad(CMakePackage):
    """FreeCAD is an open-source parametric 3D modeler made primarily
    to design real-life objects of any size. Parametric modeling
    allows you to easily modify your design by going back into your
    model history to change its parameters."""

    homepage = "https://www.freecad.org/"
    url = "https://github.com/FreeCAD/FreeCAD/archive/refs/tags/0.20.2.tar.gz"
    git = "https://github.com/FreeCAD/FreeCAD"

    maintainers("aweits")

    license("LGPL-2.0-or-later")

    version(
        "1.1.4",
        sha256="674f2c42dc060b71c8b052c70b04a9a995dde6cb868fe568615d3ff3f2717748",
        url="https://github.com/FreeCAD/FreeCAD/releases/download/1.1.4/freecad_source_1.1.4.tar.gz",
    )
    version("1.0.2", commit="256fc7eff3379911ab5daf88e10182c509aa8052", submodules=True)
    version("1.0.1", commit="878f0b8c9c72c6f215833a99f2762bc3a3cf2abd", submodules=True)
    version("0.20.2", sha256="46922f3a477e742e1a89cd5346692d63aebb2b67af887b3e463e094a4ae055da")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("fortran", type="build")  # generated

    depends_on("opencascade")
    depends_on("xerces-c")
    depends_on("vtk")
    depends_on("med")
    depends_on(
        "boost+python+filesystem+date_time+graph+iostreams+program_options+regex+serialization+system+thread"  # noqa: E501
    )
    depends_on("qt@5:", when="@:1.0")
    depends_on("swig", type="build")
    depends_on("netgen")
    depends_on("pcl")
    depends_on("coin3d")
    depends_on("python")
    depends_on("gmsh+opencascade")
    depends_on("py-pyside2@1.2.4:", when="@:1.0", type=("build", "run"))
    depends_on("py-matplotlib@3.0.2:", type=("build", "run"))
    depends_on("py-six@1.12.0:", type=("build", "run"))
    depends_on("py-markdown@3.2.2:", type=("build", "run"))
    depends_on("py-pivy", type=("build", "run"))
    depends_on("py-pybind11", type="build")

    with when("@1.1.4:"):
        depends_on("cmake@3.22:", type="build")
        depends_on("python@3.10:")
        depends_on("qt-base@6.11+gui+network+opengl+widgets")
        depends_on("qt-svg+widgets")
        depends_on("qt-tools+designer+linguist")
        depends_on("py-pyside6@6.11+svg+tools", type=("build", "link", "run"))
        depends_on("fmt")
        depends_on("icu4c")
        depends_on("yaml-cpp")
        depends_on("zlib-api")
        depends_on("xerces-c@3.2:")
        depends_on("med+shared")
        depends_on("pkgconfig", type="build")

    def patch(self):
        if self.spec.satisfies("@:1.0"):
            filter_file(
                "# include <Standard_TooManyUsers.hxx>",
                "",
                "src/Mod/Part/App/OCCError.h",
                string=True,
            )
        filter_file('putenv("PYTHONPATH=");', "", "src/Main/MainGui.cpp", string=True)
        filter_file('_putenv("PYTHONPATH=");', "", "src/Main/MainGui.cpp", string=True)
        if self.spec.satisfies("@=1.1.4 platform=linux"):
            filter_file(
                "config.isolated = 0;",
                "config.isolated = 0;\n    config.use_environment = 1;",
                "src/Base/Interpreter.cpp",
                string=True,
            )

    def setup_build_environment(self, env):
        if self.spec.satisfies("@1.1.4: platform=linux") and "gcc-runtime" in self.spec:
            # CMake imports Shiboken in Python, where libstdc++ is not already loaded.
            env.prepend_path("LD_LIBRARY_PATH", self.spec["gcc-runtime"].prefix.lib)

    def setup_run_environment(self, env):
        if self.spec.satisfies("@1.1.4:"):
            env.prepend_path("PYTHONPATH", self.prefix.Ext)

    def cmake_args(self):
        args = []
        if self.spec.satisfies("@:1.0"):
            # The legacy Web module requires QtWebKit.
            args.append(self.define("BUILD_WEB", False))
        args.append("-DFREECAD_USE_PYBIND11:BOOL=ON")
        args.append("-DFREECAD_USE_PCL:BOOL=ON")
        if self.spec.satisfies("@1.1.4:"):
            args.extend(
                [
                    self.define("FREECAD_QT_VERSION", "6"),
                    self.define("Python3_ROOT_DIR", self.spec["python"].prefix),
                    self.define("FETCHCONTENT_FULLY_DISCONNECTED", True),
                    self.define("INSTALL_TO_SITEPACKAGES", False),
                ]
            )
        if self.spec.satisfies("@1.1.4: platform=linux"):
            python = self.spec["python"]
            bindings = join_path(self.spec["py-pyside6"].prefix, python.package.platlib)
            args.extend(
                [
                    self.define("Python_EXECUTABLE", python.command.path),
                    self.define(
                        "PySide6_DIR", join_path(bindings, "PySide6", "lib", "cmake", "PySide6")
                    ),
                    self.define(
                        "Shiboken6_DIR",
                        join_path(bindings, "shiboken6", "lib", "cmake", "Shiboken6"),
                    ),
                ]
            )
        # TODO:
        #       args.append("-DBUILD_FEM_NETGEN:BOOL=ON")
        #       args.append("-DNETGEN_INCLUDEDIR={}".format(self.spec["netgen"].prefix.include))
        return args
