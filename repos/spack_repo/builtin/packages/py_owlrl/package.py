# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyOwlrl(PythonPackage):
    """A simple implementation of the OWL2 RL Profile, as well as a basic
    RDFS inference, on top of RDFLib. Based mechanical forward chaining.
    """

    homepage = "https://github.com/RDFLib/OWL-RL"
    pypi = "owlrl/owlrl-5.2.3.tar.gz"

    version("7.6.2", sha256="c743f35c2d908396e77823852bb1ebbce88340cd49961493983bec42c93283a8")
    version("6.0.2", sha256="904e3310ff4df15101475776693d2427d1f8244ee9a6a9f9e13c3c57fae90b74")
    version("5.2.3", sha256="b1891d75b2c2fb0db9e1504a9b12dab738ed89236414c51393d1030597004342")

    depends_on("python@3.9:", type=("build", "run"), when="@7.1.4:")
    depends_on("py-setuptools", type="build", when="@:6")
    depends_on("py-poetry-core@2:", type="build", when="@7.6:")
    depends_on("py-rdflib@5.0.0:", type=("build", "run"), when="@5:")
    depends_on("py-rdflib@6.0.2:", type=("build", "run"), when="@6:")
    depends_on("py-rdflib@7.6:", type=("build", "run"), when="@7.6:")
