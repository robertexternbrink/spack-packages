# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBlosum(PythonPackage):
    """The BLOcks SUbstitution Matrices (BLOSUM) are used to score alignments between protein \
    sequences and are therefore mainly used in bioinformatics."""

    homepage = "https://github.com/not-a-feature/blosum"
    pypi = "blosum/blosum-2.0.3.tar.gz"

    license("GPL-3.0", checked_by="ashim-mahara")

    version("2.2.0", sha256="6200425b534c3b82d2dca303bbc685274e6adf34f9a257671f85291b20766c35")
    version("2.0.3", sha256="6fee68975c04211fc7c298f58cbf1e5b021ea2879e51456d934238e89ea2ae9b")

    depends_on("py-setuptools@42:", type="build")
    depends_on("py-setuptools@61.0:", type="build", when="@2.2:")
    depends_on("python@3.8:", type=("build", "run"))
