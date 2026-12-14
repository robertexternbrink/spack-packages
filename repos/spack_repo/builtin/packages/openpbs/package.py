# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Openpbs(AutotoolsPackage):
    """OpenPBS software optimizes job scheduling and workload
    management in high-performance computing (HPC) environments - clusters,
    clouds, and supercomputers - improving system efficiency and people's
    productivity."""

    homepage = "https://www.openpbs.org"
    url = "https://github.com/openpbs/openpbs/archive/v19.1.3.tar.gz"

    license("AGPL-3.0-only")

    version("23.06.06", sha256="689df6caa101422237118d81f9cfb0e6cad432209c77a6b3b8021cf984a91a90")
    version("20.0.1", sha256="685a4abcea92bf518df02b544d25e237ae8cef76f86525f7bf3554812e9f50fa")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("diffutils", type="build")
    depends_on("flex", type="build")
    depends_on("bison", type="build")
    depends_on("perl", type="build")

    depends_on("ssmtp", type=("build", "run"))
    depends_on("xauth", type=("build", "run"))

    depends_on("python@3.6:", type=("build", "link", "run"), when="@22:")
    depends_on("python@3.5:3.9", type=("build", "link", "run"), when="@:21")

    depends_on("libx11")
    depends_on("libxt")
    depends_on("libice")
    depends_on("libsm")
    depends_on("openssl")
    depends_on("postgresql")
    depends_on("expat")
    depends_on("libedit")
    depends_on("ncurses")
    depends_on("hwloc")
    depends_on("hwloc@:1", when="@:21")
    depends_on("libical@:3")
    depends_on("swig")
    depends_on("tcl")
    depends_on("tk")
    depends_on("zlib-api")

    # Older releases require explicit library prefixes for non-system installs.
    patch("with_lib.patch", when="@:21")

    # The package does not really depend on libcrypt but links to it. We
    # eliminate this redundant dependency to avoid linking to a system library.
    patch("no_crypt.patch", when="@:21")

    # Fix installation directories.
    patch("install.patch")

    # Link to the dynamic library of Python instead of the static one.
    patch("python.patch", when="@:21")

    # Python 3.11 removed eval.h. Upstream now includes Python.h directly.
    patch(
        "https://github.com/openpbs/openpbs/commit/1d17427c010c8b288511a6d7b42784a3b5aec830.patch?full_index=1",
        sha256="70d0b8b8cb2986683e02acc0ba722c6407a8f1bc291e55192b189acdbc531bcc",
        when="@23.06.06",
    )

    # Provides PBS functionality
    provides("pbs")

    @when("@22:")
    def patch(self):
        # With a separate terminfo library, tgetent is exported by libtinfo.
        if self.spec["ncurses"].satisfies("+termlib"):
            filter_file("ncurses", "tinfo", "m4/with_editline.m4", string=True)

        # The configure macro assumes that Tcl and Tk share a prefix.
        filter_file(
            r'\$tcl_dir(?=/lib[^"]*/tkConfig\.sh)',
            self.spec["tk"].prefix,
            "m4/with_tcl.m4",
        )

    def setup_build_environment(self, env):
        # Autoconf can select C23, which changes the meaning of empty parameter lists.
        if self.spec.satisfies("@23.06.06"):
            env.append_flags("CFLAGS", "-std=gnu17")

    def autoreconf(self, spec, prefix):
        Executable("./autogen.sh")()

    def configure_args(self):
        args = [
            "--x-includes=%s" % self.spec["libx11"].prefix.include,
            "--x-libraries=%s" % self.spec["libx11"].prefix.lib,
            "--with-pbs-server-home=%s" % self.spec.prefix.var.spool.pbs,
            "--with-pbs-conf-file=%s" % self.spec.prefix.etc.join("pbs.conf"),
            "--with-sendmail=%s" % self.spec["ssmtp"].prefix.sbin.sendmail,
            "--with-swig=%s" % self.spec["swig"].prefix,
            "--with-tcl=%s" % self.spec["tcl"].prefix,
            "--with-xauth=xauth",
        ]
        if self.spec.satisfies("@:21"):
            args.extend(
                [
                    "--with-database-dir=%s" % self.spec["postgresql"].prefix,
                    "--with-expat=%s" % self.spec["expat"].prefix,
                    "--with-editline=%s" % self.spec["libedit"].prefix,
                    "--with-hwloc=%s" % self.spec["hwloc"].prefix,
                    "--with-libical=%s" % self.spec["libical"].prefix,
                    "--with-tk=%s" % self.spec["tk"].prefix,
                    "--with-libz=%s" % self.spec["zlib-api"].prefix,
                ]
            )
        else:
            # Explicit prefixes force static archives. Let the compiler wrappers
            # locate shared libraries and skip the unused libcrypt probe.
            args.extend(
                ["--with-python=%s" % self.spec["python"].prefix, "ac_cv_lib_crypt_crypt=no"]
            )
        return args

    def install(self, spec, prefix):
        # Parallel install targets can overwrite etc/pbs.csh concurrently.
        make("install", parallel=False)

    @run_after("install")
    def post_install(self):
        # Calling the postinstall script requires root privileges
        # Executable(self.prefix.libexec.pbs_postinstall)()
        tty.warn(
            self.spec.format(
                "To finalize the installation of {name}, you need to run "
                '"{prefix}/libexec/pbs_postinstall" with root privileges'
            )
        )
