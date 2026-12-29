# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMailchecker(PythonPackage):
    """Cross-language email validation. Backed by a database of thousands
    throwable email providers"""

    homepage = "https://github.com/FGRibreau/mailchecker"
    pypi = "mailchecker/mailchecker-4.0.3.tar.gz"

    license("MIT")

    version("6.0.21", sha256="b4c668403bc32cfaa96e7585914778429c9d748e558d2e6abb599b12f0997904")
    version("4.0.3", sha256="00dbe9739c754366233eb3887c5deef987672482a26e814314c3e749fc7b1d1f")

    depends_on("py-setuptools", type="build")
    depends_on("python@3.6:", type=("build", "run"), when="@6.0.21:")
