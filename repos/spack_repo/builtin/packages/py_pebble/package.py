# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPebble(PythonPackage):
    """Threading and multiprocessing eye-candy."""

    homepage = "https://github.com/noxdafox/pebble"
    pypi = "Pebble/Pebble-5.0.3.tar.gz"

    license("LGPL-3.0-only")

    version(
        "5.2.3",
        sha256="6fce8cc8cbf367588406f66e4b62ec36e22594a6c720bff1d08cc2e565a66af3",
        url="https://files.pythonhosted.org/packages/source/P/Pebble/pebble-5.2.3.tar.gz",
    )
    version("5.0.3", sha256="bdcfd9ea7e0aedb895b204177c19e6d6543d9962f4e3402ebab2175004863da8")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("python@3.10:", type=("build", "run"), when="@5.2.3:")
    depends_on("py-setuptools", type="build")
