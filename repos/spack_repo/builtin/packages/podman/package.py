# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import sys

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *

_is_macos = sys.platform == "darwin"


def write_containers_conf(pkg_obj, dep_names):
    """
    writes podman runtime dependency paths to containers.conf
    args:
        pkg_obj: the self object during the install() phase
        dep_names (list): strings of the dependencies to add to the config
    """

    # podman requires its runtime deps to be in a configured directory
    # https://github.com/containers/common/blob/main/docs/containers.conf.5.md
    # we choose the user-friendly option of CONTAINERS_CONF_OVERRIDE, which respects
    # existing configurations set by the user
    helper_dirs = ", ".join(f'"{x}"' for x in [pkg_obj.spec[dep].prefix.bin for dep in dep_names])

    config = f"""
    [engine]
    helper_binaries_dir=[{helper_dirs}]
    """

    with open(join_path(pkg_obj.prefix, "containers.conf"), "w") as f:
        f.write(config)


class Podman(Package):
    """An optionally rootless and daemonless container engine: alias docker=podman"""

    homepage = "https://podman.io"
    url = "https://github.com/containers/podman/archive/refs/tags/v4.3.1.tar.gz"
    maintainers("alecbcs")

    license("Apache-2.0")

    version("6.2.1", sha256="10a56f6a36c4f7ea19956d7298615a6ff1f46978fc36d31dfe31be14899d10fb")
    version(
        "5.8.11",
        sha256="2d366d599ef0577f5485265983dbb26e824813c40948d1d102dabd860b438006",
        preferred=True,
    )

    # CVE-2025-6032
    with default_args(deprecated=True):
        version("5.5.1", sha256="00d02f85ad27a46e77456fef1be81865a43147544ed2487e6c4c8decd0e3748f")
        version("4.9.3", sha256="37afc5bba2738c68dc24400893b99226c658cc9a2b22309f4d7abe7225d8c437")
        version("4.8.3", sha256="3a99b6c82644fa52929cf4143943c63d6784c84094892bc0e14197fa38a1c7fa")
    version("4.7.2", sha256="10346c5603546427bd809b4d855d1e39b660183232309128ad17a64969a0193d")
    version("4.6.2", sha256="2d8e04f0c3819c3f0ed1ca5d01da87e6d911571b96ae690448f7f75df41f2ad1")
    version("4.5.1", sha256="ee2c8b02b7fe301057f0382637b995a9c6c74e8d530692d6918e4c509ade6e39")
    version("4.3.1", sha256="455c29c4ee78cd6365e5d46e20dd31a5ce4e6e1752db6774253d76bd3ca78813")
    version("3.4.7", sha256="4af6606dd072fe946960680611ba65201be435b43edbfc5cc635b2a01a899e6e")
    version("3.4.2", sha256="b0c4f9a11eb500b1d440d5e51a6c0c632aa4ac458e2dc0362f50f999eb7fbf31")

    depends_on("c", type="build")  # generated

    requires(
        "@5.5.1:",
        when="platform=darwin",
        msg="podman for macOS is only supported on version 5.5.1 and above.",
    )
    requires("platform=linux", when="@6:", msg="Podman 6 is currently packaged for Linux only")

    # see https://github.com/containers/podman/issues/22121
    if _is_macos and macos_version() < Version("13"):
        conflicts("platform=darwin", msg="podman for macOS requires Ventura or later")

    # See <https://github.com/containers/podman/issues/16996> for the
    # respective issue and the suggested patch
    # issue was fixed as of 4.4.0
    patch("markdown-utf8.diff", when="@4:4.3.1")

    depends_on("go@1.23.3:", type="build", when="@5.5.1:")
    depends_on("go@1.26.0:", type="build", when="@5.8.11:5")
    depends_on("go@1.26.8:", type="build", when="@6:")
    depends_on("go", type="build")
    depends_on("go-md2man", type="build")
    depends_on("gmake", type="build")

    with when("platform=linux"):
        depends_on("pkgconfig", type="build")
        depends_on("python", type="build", when="@5.8.11:")
        depends_on("cni-plugins", type="run", when="@:5")
        depends_on("netavark@2:", type="run", when="@6:")
        depends_on("aardvark-dns@2:", type="run", when="@6:")
        depends_on("conmon", type="run")
        depends_on("runc", type="run")
        depends_on("slirp4netns", type="run", when="@:5")
        depends_on("passt", type="run", when="@5.5.1:")
        depends_on("gpgme")
        depends_on("libassuan")
        depends_on("libgpg-error")
        depends_on("libseccomp")

    with when("platform=darwin"):
        # for context on the dependencies (strictness of version constraints), see
        # https://github.com/containers/podman/blob/#{version}/contrib/pkginstaller/Makefile
        # via https://github.com/Homebrew/homebrew-core/blob/master/Formula/p/podman.rb
        # the gvproxy constraint is listed at podman/go.mod --> gvisor-tap-vsock
        depends_on("gvproxy@0.8.6", type="run", when="@5.5.1")
        depends_on("vfkit@0.6.1", type="run", when="@5.5.1")
        depends_on("gvproxy@0.9.0", type="run", when="@5.8.11:5")
        depends_on("vfkit@0.6.4", type="run", when="@5.8.11:5")

    def setup_build_environment(self, env):
        env.set("GOCACHE", join_path(self.stage.path, "go-build"))

    @when("@5.5.1:5")
    def setup_run_environment(self, env):
        # sets configuration for runtime dependencies
        # needs to be set any time a user loads the package
        env.set("CONTAINERS_CONF_OVERRIDE", join_path(self.prefix, "containers.conf"))

    @when("platform=darwin")
    def install(self, spec, prefix):
        # macos-specific installation
        # ported from the homebrew formula
        mkdirp(prefix.bin)
        make("podman-remote")
        make("podman-mac-helper")
        install("bin/darwin/podman", prefix.bin)
        install("bin/darwin/podman-mac-helper", prefix.bin)

        write_containers_conf(self, ["gvproxy", "vfkit"])

    @when("platform=linux")
    def patch(self):
        new_module = self.spec.satisfies("@5.8.11:")
        common = "go.podman.io" if new_module else "github.com/containers"
        config_dir = join_path("vendor", common, "common", "pkg", "config")
        defs = FileFilter(join_path(config_dir, "default.go"))

        # Prepend the provided runc executable to podman's built-in runc search path
        defs.filter('"runc": {', '"runc": {' + '"{0}",'.format(self.spec["runc"].prefix.sbin.runc))
        conmon_init = "c.ConmonPath.Set([]string{" if new_module else "ConmonPath = []string{"
        defs.filter(
            conmon_init,
            conmon_init + f'\n        "{self.spec["conmon"].prefix.bin.conmon}",',
            string=True,
        )

        if self.spec.satisfies("@6:"):
            helper_dirs = (
                self.spec["netavark"].prefix.libexec.podman,
                self.spec["aardvark-dns"].prefix.libexec.podman,
                self.spec["passt"].prefix.bin,
            )
            helpers_init = "var defaultHelperBinariesDir = []string{"
            filter_file(
                helpers_init,
                helpers_init + "".join(f'\n\t"{directory}",' for directory in helper_dirs),
                join_path(config_dir, "config_linux.go"),
                string=True,
            )
            return

        # Prepend the provided cni-plugins directory to the cni-plugin search path
        defs.filter(
            r"DefaultCNIPluginDirs = \[\]string{",
            "DefaultCNIPluginDirs = []string{"
            + '\n        "{0}",'.format(self.spec["cni-plugins"].prefix.bin),
        )
        engine_init, network_path = (
            ("c := new(EngineConfig)", "c.NetworkCmdPath")
            if new_module
            else ("cniConfig := _cniConfigDir", "defaultEngineConfig.NetworkCmdPath")
        )
        slirp = self.spec["slirp4netns"].prefix.bin.slirp4netns
        defs.filter(
            engine_init,
            engine_init + f'\n        {network_path} = "{slirp}"',
            string=True,
        )

        # Use the Podman install prefix for the packaged configuration fallback.
        if new_module:
            filter_file(
                r"/usr/share/", f"{self.prefix}/share/", join_path(config_dir, "config_linux.go")
            )
        else:
            filter_file(r"/usr", self.prefix, join_path(config_dir, "config.go"))

    @when("platform=linux")
    def install(self, spec, prefix):
        podman6 = spec.satisfies("@6:")
        if podman6:
            # Set the packaged fallback, preserving user and admin policy paths.
            policy_dir = prefix.share.containers
            env["EXTRA_LDFLAGS"] = (
                f"-X go.podman.io/storage/pkg/configfile.systemConfigPath={policy_dir}"
            )
            make("-e", f"PREFIX={prefix}", "BUILDTAGS=seccomp exclude_graphdriver_btrfs")
        else:
            image = "go.podman.io" if spec.satisfies("@5.8.11:5") else "github.com/containers"
            policy_dir = prefix.etc.containers
            env["EXTRA_LDFLAGS"] = (
                f"-X {image}/image/v5/signature.systemDefaultPolicyPath={policy_dir}/policy.json"
            )
            # The devicemapper and btrfs drivers are not enabled in this recipe.
            tags = "seccomp exclude_graphdriver_devicemapper exclude_graphdriver_btrfs cni"
            make("-e", "BUILDTAGS=" + tags)
        # Build and installation need to be in two separate make calls.
        make("install", "PREFIX=" + prefix)
        mkdirp(policy_dir)
        install("test/policy.json", policy_dir)
        # Cleanup directory trees which are created as part of the go build process
        remove_linked_tree(prefix.src)
        remove_linked_tree(prefix.pkg)

        # passt becomes a dep on newer versions of podman
        if spec.satisfies("@5.5.1:5"):
            write_containers_conf(self, ["passt"])
