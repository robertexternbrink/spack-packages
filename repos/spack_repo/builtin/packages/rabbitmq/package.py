# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Rabbitmq(Package):
    """
    RabbitMQ is lightweight and easy to deploy on premises and in the cloud.
    It supports multiple messaging protocols. RabbitMQ can be deployed in
    distributed and federated configurations to meet high-scale,
    high-availability requirements.
    """

    homepage = "https://www.rabbitmq.com/"
    url = "https://github.com/rabbitmq/rabbitmq-server/releases/download/v4.4.2/rabbitmq-server-generic-unix-4.4.2.tar.xz"

    license("MPL-1.1 AND MIT", when="@:3.6.15")
    license("MPL-2.0 AND Apache-2.0", when="@4.4:")

    version("4.4.2", sha256="0760d7f6e6701efce0cd2dd54a74eb17676b82934247b46cf674137c98d99280")
    version(
        "3.6.15",
        sha256="04e6a291642f80e87fc892d5e8ea309fb3fab85ebb64a79a70dfe6c6cfde36fb",
        deprecated=True,
    )

    depends_on("erlang@27:29", type="run", when="@4.4:")

    def url_for_version(self, version):
        if version < Version("3.7"):
            return f"https://github.com/rabbitmq/rabbitmq-server/releases/download/rabbitmq_v{version.underscored}/rabbitmq-server-generic-unix-{version}.tar.xz"
        return super().url_for_version(version)

    @when("@4.4:")
    def setup_run_environment(self, env):
        env.prepend_path("PATH", self.prefix.sbin)

    def install(self, spec, prefix):
        install_tree(".", prefix)
