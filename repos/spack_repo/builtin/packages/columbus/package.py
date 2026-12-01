# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Columbus(Package):
    """COLUMBUS is a multireference electronic structure program suite.

    This package builds the serial standard and analytic gradient programs
    with the upstream GNU configuration.
    """

    homepage = "https://columbus-program-system.gitlab.io/columbus/columbus_main.html"
    git = "https://gitlab.com/columbus-program-system/columbus.git"

    maintainers("robertexternbrink")

    license("LGPL-3.0-only")
    version("7.3.1", commit="fc1bc02bed0cca8644af6922037a757c2c4c8c79")

    requires("platform=linux target=x86_64:")
    requires("%c,fortran=gcc")

    depends_on("c", type="build")
    depends_on("fortran", type="build")
    depends_on("gmake", type="build")
    depends_on("ncurses")
    depends_on("openblas+fortran~ilp64 symbol_suffix=none")
    depends_on("perl", type=("build", "run"))
    depends_on("tcsh", type="run")

    def setup_build_environment(self, env):
        # Upstream invokes gmake in several independently generated directories.
        env.set("MAKEFLAGS", "-j1")

    def build(self, spec, prefix):
        machine = join_path("Columbus", "machine.cfg", "linux64.gnu")
        filter_file(r"=gcc ", f"={spack_cc} ", machine)
        filter_file(r"=gfortran ", f"={spack_fc} ", machine)
        install("install.config.gnu", "install.config")
        filter_file(r"^CPPL .*$", f"CPPL {spack_cc} -E -x c -traditional", "install.config")
        filter_file(
            r"^BLASLIBRARY .*", f"BLASLIBRARY {spec['openblas'].libs.ld_flags}", "install.config"
        )
        with open("install.config", "a", encoding="utf-8") as config:
            config.write(f"PERL {spec['perl'].prefix.bin.perl}\n")

        installer = Executable("./install.automatic")
        installer("cpan")
        installer("-p", "linux64.gnu", "standard", "grad")

    def install(self, spec, prefix):
        self.build(spec, prefix)
        columbus = prefix.libexec.columbus
        install_tree(
            "Columbus",
            columbus,
            ignore=lambda name: name in ("colperl", "source", "temp"),
        )
        # The integral program uses the basis sets supplied with the source tree.
        install_tree(
            join_path("Columbus", "source", "iargos"),
            join_path(columbus, "source", "iargos"),
        )
        for config in (prefix.libexec.join("install.config"), columbus.join("install.config")):
            install("install.config", config)
            filter_file(r"^COLUMBUS .*", f"COLUMBUS {columbus}", config)
        filter_file(r"^#!/bin/csh", f"#!{spec['tcsh'].prefix.bin.tcsh}", columbus.runtests)
        install("LICENSE", columbus)
        mkdirp(prefix.bin)
        for command in ("runc", "colinp", "prepinp"):
            symlink(join_path(columbus, command), join_path(prefix.bin, command))

    def setup_run_environment(self, env):
        env.set("COLUMBUS", self.prefix.libexec.columbus)

    def test_water_fci(self):
        """Compare a serial water calculation to the upstream reference."""
        columbus = self.prefix.libexec.columbus
        example = join_path(columbus, "EXAMPLES", "SP-CALC", "H2O-FCI")
        work = "water-fci"
        install_tree(join_path(example, "INPUTS"), work)

        with working_dir(work):
            runc = Executable(self.prefix.bin.runc)
            runc.add_default_env("OPENBLAS_NUM_THREADS", "1")
            runc.add_default_env("OMP_NUM_THREADS", "1")
            with open("logfile.new", "w", encoding="utf-8") as log:
                runc("-m", "100", output=log)
            install(join_path(example, "LISTINGS", "logfile"), "logfile.reference")
            install(join_path(example, "test.config"), ".")
            verify = Executable(join_path(columbus, "perlscripts", "verify.pl"))
            assert "ALL TESTS PASSED (5)" in verify(output=str, error=str)
