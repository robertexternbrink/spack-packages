# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyIsaRwval(PythonPackage):
    """Metadata tracking tools help to manage an increasingly diverse set
    of life science, environmental and biomedical experiments
    """

    homepage = "https://github.com/ISA-tools/isa-rwval"
    pypi = "isa-rwval/isa-rwval-0.10.10.tar.gz"

    version(
        "0.10.11",
        sha256="f2c953b36e7982c4aaf2e232687945033bb80ecc860ce4c5abe729aedc2d28ad",
        url="https://files.pythonhosted.org/packages/source/i/isa-rwval/isa_rwval-0.10.11.tar.gz",
    )
    version("0.10.10", sha256="3e9fcf37d5e5ff7e92cf28069ecd95d1e62a4025c2d667519da382e5c2258e51")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@0.10.11:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77.0.1:", type="build", when="@0.10.11:")

    depends_on("py-networkx@2.5", type=("build", "run"))
