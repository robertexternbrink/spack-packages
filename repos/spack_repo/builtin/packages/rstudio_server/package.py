# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from os.path import dirname

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *
from spack.util.filesystem import find


class RstudioServer(Package):
    """Open-source RStudio Server, the browser-based R IDE.

    This package installs the Posit RHEL 9/10 distribution into the Spack
    prefix. Site configuration and service registration are managed separately.
    """

    homepage = "https://posit.co/products/open-source/rstudio/"

    maintainers("robertexternbrink")

    license("AGPL-3.0-only")
    # The upstream RPM includes third-party tools with separate terms.
    redistribute(source=False, binary=False)

    version(
        "2026.11.1.204",
        sha256="fcaca650f9f1e7800da152ef146798fd7f5b35a0f55109b5a1f5dd2028f6227e",
        url="https://download2.rstudio.org/server/rhel9/x86_64/rstudio-server-rhel-2026.11.1-204-x86_64.rpm",
        expand=False,
    )

    requires("platform=linux target=x86_64:")
    requires(
        "os=almalinux9",
        "os=almalinux10",
        "os=centos9",
        "os=centos10",
        "os=redhat9",
        "os=redhat10",
        "os=rhel9",
        "os=rhel10",
        "os=rocky9",
        "os=rocky10",
        policy="one_of",
        msg="The Posit RPM targets RHEL 9/10 and compatible distributions.",
    )

    depends_on("cpio", type="build")
    depends_on("patchelf@0.14:", type="build")
    depends_on("rpm", type="build")

    depends_on("acl", type=("link", "run"))
    depends_on("glib", type=("link", "run"))
    depends_on("libsecret", type=("link", "run"))
    depends_on("linux-pam", type=("link", "run"))
    depends_on("openssl@3:", type=("link", "run"))
    depends_on("r", type=("link", "run"))
    depends_on("sqlite", type=("link", "run"))
    depends_on("util-linux-uuid", type=("link", "run"))
    depends_on("zlib-api", type=("link", "run"))

    def install(self, spec, prefix):
        rpm2cpio = Executable(spec["rpm"].prefix.bin.rpm2cpio)
        cpio = Executable(spec["cpio"].prefix.bin.cpio)
        with open("payload.cpio", "wb") as stream:
            rpm2cpio(self.stage.archive_file, output=stream)
        with open("payload.cpio", "rb") as stream, working_dir("payload", create=True):
            cpio("-id", "--no-absolute-filenames", "--quiet", input=stream)

        app = prefix.libexec.join("rstudio-server")
        install_tree(join_path("payload", "usr", "lib", "rstudio-server"), app)

        # The RPM binaries originally use system search paths.
        runtime_libraries = (
            ("acl", ["libacl.so.1"]),
            ("glib", ["libglib-2.0.so.0"]),
            ("libsecret", ["libsecret-1.so.0"]),
            ("linux-pam", ["libpam.so.0"]),
            ("openssl", ["libcrypto.so.3", "libssl.so.3"]),
            ("r", ["libR.so"]),
            ("sqlite", ["libsqlite3.so.0"]),
            ("util-linux-uuid", ["libuuid.so.1"]),
            ("zlib-api", ["libz.so.1"]),
        )
        directories = []
        for dependency, libraries in runtime_libraries:
            root = spec[dependency].prefix
            paths = find((root.lib64, root.lib), libraries, recursive=False)
            if not paths:
                paths = find(root, libraries, recursive=True)
            if not paths:
                raise InstallError(f"Unable to locate the RStudio libraries from {dependency}")
            directories.extend(dirname(path) for path in paths)
        runtime_path = ":".join(dict.fromkeys(directories))
        patchelf = Executable(spec["patchelf"].prefix.bin.patchelf)
        for executable in ("rserver", "rserver-pam", "rserver-url", "rpostback", "rsession"):
            patchelf("--add-rpath", runtime_path, app.bin.join(executable))
        keytar = join_path(
            app.bin, "copilot-language-server-js", "compiled", "linux", "x64", "keytar.node"
        )
        patchelf("--add-rpath", runtime_path, keytar)

        mkdirp(prefix.bin)
        symlink(app.bin.rserver, prefix.bin.rserver)

    def setup_run_environment(self, env):
        env.set("RSTUDIO_WHICH_R", self.spec["r"].prefix.bin.R)

    def test_server_help(self):
        """Check that the RStudio Server executable starts."""
        rserver = Executable(self.prefix.bin.rserver)
        assert "--rsession-which-r" in rserver("--help", output=str, error=str)
