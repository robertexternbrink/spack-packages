# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Musica(CMakePackage):
    """MUSICA - The multi-scale interface for chemistry and aerosols

    MUSICA is a software package which exposes a flexible
    API for including aerosol and gas-phase chemistry in
    many contexts across languages and platforms. It is designed to
    be used in conjunction with other software packages, such as
    climate models, to provide a comprehensive framework for
    simulating atmospheric chemistry processes.
    """

    homepage = "https://github.com/NCAR/musica"
    url = "https://github.com/NCAR/musica/archive/refs/tags/v0.17.1.tar.gz"
    git = "https://github.com/NCAR/musica.git"

    maintainers("kshores", "boulderdaze")

    license("Apache-2.0", checked_by="kshores")

    # The stand-alone test compiles a small program against the install
    test_requires_compiler = True

    # Versions
    version("0.17.2", sha256="248d040d12de737179434518159fbf1c538caa6a6ab8c27fca2f7015b356c779")
    version("0.17.1", sha256="1f7dd45c295dbaa27e31b3f496c9a3095bb00d9173fb341ea9cf86fda2995de1")
    version("0.16.0", sha256="aec7be3f46abfd334f1842acf88434c1d3d872703714641fc5a4730892a1d947")
    version("0.15.0", sha256="48a01c082d8db8731add80c691c7794e7069927fa17ec21e093ad1774b8cd30b")
    version("0.14.5", sha256="31d9c75e8a4852f8f053f43a44313f3b392911056b72f63209eb2f091c7e486a")
    version("0.14.4", sha256="8de573c1cf9100087efa6ae4871f0d0bd8b41e75a67e43b62761410e5740d0d6")
    version("0.14.2", sha256="78cdab4e355535e1201bb8a4c997187bb59014984b956525dd8ed04c22669953")
    version("0.14.1", sha256="c776fc224b4d40cbc0371726240fd7f02b142c969ce1418627f63e0e4ec81829")
    version("0.14.0", sha256="f6841780747c522bfa4a27da0ec694373e08aa2488a748cd3dea81be5472db0c")
    version("0.13.0", sha256="fec033c39d48081185fcbbab96effe0a8c0994b91d8660f9b91d12ebad3b29d4")
    version("0.12.0", sha256="e81279fbdd42af8bf6540f18e72857ed34e081421a90333c77f9952a3069363b")
    version("0.10.1", sha256="edefab03a676a449761997734e6c5b654b2c4f92ce8f1cc66ef63b8ae8ccccf1")

    # Use the release's pinned FetchContent sources from the Spack source cache.
    resource(
        name="mechanism_configuration",
        url="https://github.com/NCAR/MechanismConfiguration/archive/fa34180f5c501bf654f089b9a14305876a86eefa.tar.gz",
        sha256="6c8029e89c52b26f612502296df3af5d2e44cdb4971479ba2432d461075ec330",
        placement={"": "spack-vendor/mechanism_configuration"},
        when="@=0.17.2",
    )
    resource(
        name="micm",
        url="https://github.com/NCAR/micm/archive/e15898ce482a979594397144c76258e1ada6b79d.tar.gz",
        sha256="9cf2262e233abf6cb4ae7d0d23878e26e6cd643547345828a96cab5ec292ba6b",
        placement={"": "spack-vendor/micm"},
        when="@=0.17.2+micm",
    )
    resource(
        name="miem",
        url="https://github.com/NCAR/miem/archive/3f399ddffce31026141e9d90f483fead1f831aaf.tar.gz",
        sha256="594ef9a9e5777dbb4c721f45151b98e863d404645cb7bffc14a24618a56e26b5",
        placement={"": "spack-vendor/miem"},
        when="@=0.17.2+miem",
    )
    resource(
        name="miam",
        url="https://github.com/NCAR/miam/archive/44ca899bc2acc4bd963898da8545a292bbf7b4de.tar.gz",
        sha256="2353eef64917cdc976d71bdeec19b7a48090797e50dd21ab6e5a29001c4d4506",
        placement={"": "spack-vendor/miam"},
        when="@=0.17.2+miam",
    )
    resource(
        name="tuvx",
        url="https://github.com/NCAR/tuv-x/archive/ebec1cb47084fd102e338fb896c6d2b80fbcd292.tar.gz",
        sha256="7bde1d646eed589226236d9ad8c566cd11b92e3b18df9a3f32fb3fd616bbe3e0",
        placement={"": "spack-vendor/tuvx"},
        when="@=0.17.2+tuvx",
    )
    resource(
        name="googletest",
        url="https://github.com/google/googletest/archive/be03d00f5f0cc3a997d1a368bee8a1fe93651f48.tar.gz",
        sha256="92c9f67f20c6cc71589408d6d7d25e8c82df045b432da5993b51837e637b93fa",
        placement={"": "spack-vendor/googletest"},
        when="@=0.17.2+tests",
    )
    resource(
        name="fmt",
        url="https://github.com/fmtlib/fmt/archive/refs/tags/12.1.0.tar.gz",
        sha256="ea7de4299689e12b6dddd392f9896f08fb0777ac7168897a244a6d6085043fea",
        placement={"": "spack-vendor/fmt"},
        when="@=0.17.2",
    )
    resource(
        name="yaml-cpp",
        url="https://github.com/jbeder/yaml-cpp/archive/65c1c270dbe7eec37b2df2531d7497c4eea79aee.tar.gz",
        sha256="a4620d507af30c8037b1bd89f40e8fe415798850a2d1fda4367d2e3ffd1f41a5",
        placement={"": "spack-vendor/yaml-cpp"},
        when="@=0.17.2",
    )

    # Options from CMake
    variant("fortran", default=False, description="Build Fortran interface")
    variant("tests", default=False, description="Enable tests")
    variant("mpi", default=False, description="Enable MPI support")
    variant("openmp", default=False, description="Enable OpenMP support")
    variant("micm", default=True, description="Enable MICM support")
    variant("miam", default=True, description="Enable MIAM support", when="@0.16.0:")
    variant("miem", default=True, description="Enable MIEM support", when="@0.16.1:")
    variant("tuvx", default=True, description="Enable TUV-x support")
    variant("javascript", default=False, description="Build the JavaScript addon")
    variant("julia", default=False, description="Build the Julia wrapper")
    variant("shared", default=False, description="Build MUSICA as shared libraries")

    # Dependencies
    depends_on("cmake@3.21:", type="build")
    depends_on("cmake@3.24:", type="build", when="@0.14.2:")
    # mechanism_configuration needs C++23, and CMake only knows the NVHPC C++23 flag from 3.31
    depends_on("cmake@3.31:", type="build", when="@0.16.0: %nvhpc")
    # The stand-alone test also reads the installed .pc files
    depends_on("pkgconfig", type=("build", "test"))
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("mpi", when="+mpi")
    depends_on("netcdf-c", when="+miem")
    depends_on("netcdf-fortran", when="+tuvx")
    depends_on("libcxxwrap-julia", when="+julia")
    depends_on("node-js", type=("build", "run"), when="+javascript")
    depends_on("npm", type="build", when="+javascript")

    def cmake_args(self):
        args = [
            self.define_from_variant("MUSICA_BUILD_FORTRAN_INTERFACE", "fortran"),
            self.define("MUSICA_ENABLE_INSTALL", True),
            self.define_from_variant("MUSICA_ENABLE_TESTS", "tests"),
            self.define_from_variant("MUSICA_ENABLE_MPI", "mpi"),
            self.define_from_variant("MUSICA_ENABLE_OPENMP", "openmp"),
            self.define_from_variant("MUSICA_ENABLE_MICM", "micm"),
            self.define_from_variant("MUSICA_ENABLE_MIAM", "miam"),
            self.define_from_variant("MUSICA_ENABLE_MIEM", "miem"),
            self.define_from_variant("MUSICA_ENABLE_TUVX", "tuvx"),
            # CARMA defaults to ON upstream, but always fetches an unreleased,
            # commit-pinned CARMA-ACOM-dev tree at build time. Keep it OFF to avoid
            # network access and unmanaged BLAS/LAPACK/netCDF dependencies.
            self.define("MUSICA_ENABLE_CARMA", False),
            # Always bundle C++ dependencies (MICM, TUV-x, etc.), since Spack builds
            # MUSICA standalone rather than as a subproject.
            self.define("MUSICA_BUNDLE_DEPENDENCIES", True),
            self.define_from_variant("MUSICA_ENABLE_JAVASCRIPT", "javascript"),
            self.define_from_variant("MUSICA_ENABLE_JULIA", "julia"),
            self.define_from_variant("MUSICA_BUILD_SHARED_LIBS", "shared"),
        ]
        if self.spec.satisfies("@=0.17.2"):
            args.append(self.define("FETCHCONTENT_FULLY_DISCONNECTED", True))
            for dependency in (
                "mechanism_configuration",
                "fmt",
                "yaml-cpp",
                "micm",
                "miem",
                "miam",
                "tuvx",
                "googletest",
            ):
                args.append(
                    self.define(
                        "FETCHCONTENT_SOURCE_DIR_" + dependency.upper(),
                        join_path(self.stage.source_path, "spack-vendor", dependency),
                    )
                )
        return args

    @run_after("install", when="@0.17.0:")
    def setup_standalone_test(self):
        """Save the test project and a small mechanism for `spack test run musica`."""
        cache_extra_test_sources(self, ["src/test/spack", "configs/v1/chapman"])

    def test_installation(self):
        """Build and run a small C++ and Fortran program against the install."""
        if not self.spec.satisfies("@0.17.0:"):
            raise SkipTest("src/test/spack is not in this release")
        source_dir = join_path(self.test_suite.current_test_cache_dir, "src", "test", "spack")
        build_dir = join_path(source_dir, "build")
        config = join_path(
            self.test_suite.current_test_cache_dir, "configs", "v1", "chapman", "config.json"
        )

        # Tests run without the build environment, so point CMake and pkg-config
        # at every dependency, the way a user's module setup would.
        prefixes = [str(self.prefix)]
        pc_dirs = []
        for dep in self.spec.traverse(root=False):
            if str(dep.prefix) not in prefixes:
                prefixes.append(str(dep.prefix))
            for libdir in (dep.prefix.lib, dep.prefix.lib64):
                pc_dir = join_path(libdir, "pkgconfig")
                if os.path.isdir(pc_dir) and pc_dir not in pc_dirs:
                    pc_dirs.append(pc_dir)
        if pc_dirs:
            existing = os.environ.get("PKG_CONFIG_PATH", "")
            if existing:
                pc_dirs.append(existing)
            os.environ["PKG_CONFIG_PATH"] = ":".join(pc_dirs)

        cmake = self.spec["cmake"].command
        ctest = Executable(self.spec["cmake"].prefix.bin.ctest)

        args = [
            "-S",
            source_dir,
            "-B",
            build_dir,
            self.define("CMAKE_PREFIX_PATH", prefixes),
            self.define("TEST_FORTRAN", self.spec.satisfies("+fortran")),
            self.define("TEST_MICM", self.spec.satisfies("+micm")),
            self.define("TEST_MIEM", self.spec.satisfies("+miem")),
            self.define("TEST_CONFIG", config),
        ]

        with test_part(self, "test_installation_cmake", purpose="configure consumer project"):
            cmake(*args)

        with test_part(self, "test_installation_build", purpose="build consumer project"):
            cmake("--build", build_dir)

        with test_part(self, "test_installation_ctest", purpose="run consumer project"):
            ctest("--test-dir", build_dir, "--output-on-failure")
