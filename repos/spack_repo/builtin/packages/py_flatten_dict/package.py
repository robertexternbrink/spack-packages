# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFlattenDict(PythonPackage):
    """A flexible utility for flattening and unflattening dict-lik objects
    in Python"""

    homepage = "https://github.com/ianlini/flatten-dict"
    pypi = "flatten-dict/flatten-dict-0.3.0.tar.gz"

    license("MIT")

    version("0.6.0", sha256="e7a9cdf79ff30ccf2ee5c9f583c02d140a802e90496898a2ca46b4ed12006a16")
    version("0.3.0", sha256="0ccc43f15c7c84c5ef387ad19254f6769a32d170313a1bcbf4ce582089313d7e")

    depends_on("python@2.7,3.5:3", type=("build", "run"))
    depends_on("python@3.10:", when="@0.5:", type=("build", "run"))

    depends_on("py-poetry@1:", when="@:0.3", type="build")
    depends_on("py-poetry-core@1:", when="@0.4:", type="build")

    with when("@:0.3"):
        depends_on("py-pathlib2@2.3:", type=("build", "run"))
        depends_on("py-pathlib2@:2", type=("build", "run"))
    with when("@:0.4"):
        depends_on("py-six@1.12:", type=("build", "run"))
        depends_on("py-six@:1", type=("build", "run"))

    def url_for_version(self, version):
        url = super().url_for_version(version)
        if version >= Version("0.5.0"):
            return url.replace("flatten-dict-", "flatten_dict-")
        return url
