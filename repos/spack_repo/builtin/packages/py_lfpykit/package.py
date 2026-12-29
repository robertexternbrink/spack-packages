# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLfpykit(PythonPackage):
    """This Python module contain freestanding implementations of electrostatic forward models
    incorporated in LFPy"""

    homepage = "https://github.com/LFPy/LFPykit"
    pypi = "lfpykit/LFPykit-0.5.tar.gz"

    license("GPL-3.0-only")

    version(
        "0.6.2",
        sha256="14420786778039872ec2dc47af9adf4ea449bd6d80094acf966c1653814b02ef",
        url="https://files.pythonhosted.org/packages/source/l/lfpykit/lfpykit-0.6.2.tar.gz",
    )
    version("0.5.1", sha256="a962029460c8173c4fec3923204e04d64c370b05740b64c2d07efbe29cbe63a6")
    version("0.5", sha256="9a7ae80ad905bb8dd0eeab8517b43c3d5b4fff2b8766c9d5a36320a7a67bd545")

    depends_on("py-setuptools", type="build")
    depends_on("py-numpy@1.15.2:", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))
    depends_on("py-scipy@1.5.2:", type=("build", "run"), when="@0.6.2:")
    depends_on("py-meautility", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@0.6.2:")
    depends_on("py-poetry-core@1.0.0:", type="build", when="@0.6.2:")
    depends_on("py-meautility@1.5.1:", type=("build", "run"), when="@0.6.2:")
