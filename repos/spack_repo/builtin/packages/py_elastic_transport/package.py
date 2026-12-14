# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyElasticTransport(PythonPackage):
    """Transport classes and utilities shared among Python Elastic client libraries"""

    homepage = "https://github.com/elastic/elastic-transport-python"
    pypi = "elastic-transport/elastic-transport-8.4.0.tar.gz"

    def url_for_version(self, version):
        filename = "elastic_transport" if version >= Version("8.13.1") else "elastic-transport"
        return f"https://files.pythonhosted.org/packages/source/e/elastic-transport/{filename}-{version}.tar.gz"

    version("9.6.2", sha256="c2d4717232b1299c904526818eafae4488c98dec75530c49b811f8680c7020fd")
    version("8.4.0", sha256="b9ad708ceb7fcdbc6b30a96f886609a109f042c0b9d9f2e44403b3133ba7ff10")

    depends_on("py-setuptools", type="build")
    depends_on("python@3.10:", when="@9.2:", type=("build", "run"))
    depends_on("py-urllib3@1.26.2:1", when="@:8", type=("build", "run"))
    depends_on("py-urllib3@2", when="@9.4:", type=("build", "run"))
    depends_on("py-sniffio", when="@9.2:", type=("build", "run"))
    depends_on("py-certifi", type=("build", "run"))
