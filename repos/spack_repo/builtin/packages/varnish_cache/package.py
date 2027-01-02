# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import shlex

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class VarnishCache(AutotoolsPackage):
    """This is Varnish Cache, the high-performance HTTP accelerator."""

    homepage = "https://www.varnish.org/"
    url = "https://github.com/varnishcache/varnish-cache/archive/refs/tags/varnish-6.4.0.tar.gz"

    license("BSD-2-Clause")

    version("9.1.1", sha256="4e8fa30ba1533798a6e1eff5a9dc0ea2217e3c28b11e83f4db6b65cfbb6c463c")
    version(
        "7.6.1",
        sha256="6cfa30d761fa5edf33322048564cda3ee99de93ee57732c10f720d98d12f1899",
        deprecated=True,
    )

    patch("docs-tcp-keepalive.patch", when="@=9.1.1")
    patch("docs-tcp-keepalive-7.6.1.patch", when="@=7.6.1")

    depends_on("c", type=("build", "run"))

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("openssl", when="@9:")
    depends_on("ncurses")
    depends_on("pcre2")
    depends_on("readline")
    depends_on("python", type=("build", "run"))
    depends_on("py-sphinx", type=("build", "run"))
    depends_on("py-docutils", type=("build", "run"))

    def url_for_version(self, version):
        if version >= Version("9"):
            return f"https://github.com/varnish/varnish/releases/download/varnish-{version}/varnish-{version}.tar.gz"
        return super().url_for_version(version)

    def setup_build_environment(self, env):
        if not self.spec.satisfies("@=7.6.1"):
            return

        env.set("ac_cv_prog_cc_c23", "no")
        if self.spec.satisfies("%gcc@15:"):
            env.append_flags("CFLAGS", "-std=gnu17")

    @run_after("configure")
    def use_vcl_runtime_compiler(self):
        # Varnish compiles VCL after installation. Keep configure's flags and
        # replace just the build wrapper with the selected C compiler.
        compiler = shlex.quote(self.spec["c"].package.cc.replace("%", "%%"))
        compiler = compiler.replace("\\", "\\\\").replace('"', r"\"")
        command = '#define VCC_CC "exec '
        filter_file(
            f"{command}{os.environ['CC']} ",
            lambda _: f"{command}{compiler} ",
            join_path(self.stage.source_path, "config.h"),
            string=True,
        )
