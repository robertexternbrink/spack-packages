# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEdamOntology(PythonPackage):
    """Versioned, Python packaged EDAM ontology (http://edamontology.org/) data."""

    homepage = "https://github.com/edamontology/edam-ontology.py"
    pypi = "edam-ontology/edam-ontology-1.25.2.tar.gz"

    license("MIT")

    version(
        "1.25.3",
        sha256="deaad6c3e8bd223f8ab58e2223e8029345d4ba6573a1c5574e444ce7e0111098",
        url="https://files.pythonhosted.org/packages/source/e/edam-ontology/edam_ontology-1.25.3.tar.gz",
    )
    version("1.25.2", sha256="608c062ecb1ec260637645f73b4157d5abd47b19058a4ccca3bf292e373b8e06")

    depends_on("python@3.5:", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@1.25.3:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", type="build", when="@1.25.3:")
