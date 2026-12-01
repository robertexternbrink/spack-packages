# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class NewtonX(Package):
    """Newton-X is a suite for nonadiabatic molecular dynamics.

    This package installs the upstream precompiled Linux distribution with
    the classical and new-series dynamics engines and the bundled helpers.
    The Python analysis and machine-learning subprojects can be installed
    separately as needed.
    """

    homepage = "https://newtonx.org/"
    url = "https://gitlab.com/api/v4/projects/66001628/packages/generic/newton-x-package/26a/newton-x-package-26a.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0-or-later")
    version("26a", sha256="66ce15b3bba454eb241ce8fbde917c53b2478e58a53720581db5df2e344195fe")

    requires("platform=linux target=x86_64:")
    depends_on("gcc-runtime@8:", type=("link", "run"))
    depends_on("openblas+fortran+shared~ilp64 symbol_suffix=none", type=("link", "run"))
    depends_on("patchelf@0.14:", type="build")
    depends_on("perl", type="run")

    def install(self, spec, prefix):
        install_tree(self.stage.source_path, prefix)
        # One classic interface has a fixed interpreter instead of using PATH.
        filter_file(
            r"^#!/usr/bin/perl",
            f"#!{spec['perl'].prefix.bin.perl}",
            join_path(prefix, "NX-CS", "bin", "run-exc_mopac.pl"),
        )

        # Both binaries were linked against separate LP64 BLAS and LAPACK
        # libraries. The selected OpenBLAS library provides both interfaces.
        patchelf = Executable(spec["patchelf"].prefix.bin.patchelf)
        openblas = spec["openblas"].libs
        soname = patchelf("--print-soname", openblas[0], output=str).strip()
        libla = join_path(prefix, "CIOVERLAP", "lib", "libla.so.0.0.0")
        interfaces = join_path(prefix, "NX-NS", "tests", "nx_interfaces_lib_smoke")
        patchelf("--replace-needed", "libblas.so.3", soname, libla)
        for binary in (libla, interfaces):
            patchelf("--replace-needed", "liblapack.so.3", soname, binary)
            patchelf("--add-rpath", ":".join(openblas.directories), binary)

        skitten = join_path(prefix, "Skitten", "bin", "skitten")
        for binary in (interfaces, skitten):
            patchelf("--add-rpath", spec["gcc-runtime"].prefix.lib, binary)

    def setup_run_environment(self, env):
        env.set("NX", self.prefix.bin)
        env.set("NXHOME", self.prefix.bin)
        env.set("CIOVERLAP", join_path(self.prefix, "CIOVERLAP", "bin"))

    def test_analytical_dynamics(self):
        """Run the bundled one-dimensional avoided-crossing example."""
        inputs = join_path(
            self.prefix,
            "NX-NS",
            "examples",
            "1D-MODELS",
            "01-SIMPLE-AVOIDED-CROSSING",
            "inputs",
        )
        work = "avoided-crossing"
        install_tree(inputs, work)

        with working_dir(work):
            nx_moldyn = Executable(self.prefix.bin.nx_moldyn)
            nx_moldyn.add_default_env("OMP_NUM_THREADS", "1")
            output = nx_moldyn(output=str, error=str)
            assert "Normal termination of Newton-X" in output
