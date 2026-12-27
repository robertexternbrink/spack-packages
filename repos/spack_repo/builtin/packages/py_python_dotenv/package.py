# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonDotenv(PythonPackage):
    """Read key-value pairs from a .env file and set them as environment variables"""

    homepage = "https://github.com/theskumar/python-dotenv"
    pypi = "python-dotenv/python-dotenv-0.19.2.tar.gz"

    maintainers("jcpunk")

    license("BSD-3-Clause")

    version("1.2.5", sha256="1167a9181eac99aaee333b23145ef2c9c4f616bb079738aa7f4ccd2bbcaac245")
    version("1.0.1", sha256="e324ee90a023d808f1959c46bcbc04446a10ced277783dc6ee09987c37ec10ca")
    version("0.19.2", sha256="a5de49a31e953b45ff2d2fd434bbc2670e8db5273606c1e737cc6b93eff3655f")

    variant("cli", default=False, description="Add commandline tools")

    depends_on("python@3.10:", when="@1.2.2:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", when="@1.2:", type="build")
    depends_on("py-click@5:", when="+cli", type=("build", "run"))

    def url_for_version(self, version):
        name = "python_dotenv" if version >= Version("1.1") else "python-dotenv"
        return f"https://files.pythonhosted.org/packages/source/p/python-dotenv/{name}-{version}.tar.gz"
