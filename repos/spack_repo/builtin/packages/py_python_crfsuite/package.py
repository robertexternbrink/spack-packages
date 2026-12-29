# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonCrfsuite(PythonPackage):
    """python-crfsuite is a python binding to CRFsuite."""

    homepage = "https://github.com/scrapinghub/python-crfsuite"
    pypi = "python-crfsuite/python-crfsuite-0.9.7.tar.gz"

    license("MIT")

    version(
        "0.9.12",
        sha256="db37fccc3bd8f0c49c28a7697ca79c89d67b3fd5bf119122866169240ac4c480",
        url="https://files.pythonhosted.org/packages/source/p/python-crfsuite/python_crfsuite-0.9.12.tar.gz",
    )
    version("0.9.7", sha256="3b4538d2ce5007e4e42005818247bf43ade89ef08a66d158462e2f7c5d63cee7")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("python@3.10:", type=("build", "run"), when="@0.9.12:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@42:", type="build", when="@0.9.11:")
    depends_on("py-cython", type="build")
