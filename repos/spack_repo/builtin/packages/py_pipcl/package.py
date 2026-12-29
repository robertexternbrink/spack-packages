# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPipcl(PythonPackage):
    """Python packaging operations, including PEP-517 support,
    for use by a setup.py script."""

    homepage = "https://github.com/ArtifexSoftware/pipcl"
    pypi = "pipcl/pipcl-4.tar.gz"

    license("AGPL-3.0", checked_by="V-Karch")

    version("13", sha256="286aba9785463c83659a565210a82a77896195d3303bff0542e825479b56daf2")
    version("4", sha256="872af57ed3be4cfce9ffe16861514f8774675f8ddbc5df91b2d9ff283bb33f8c")

    depends_on("py-packaging", type=("build", "run"), when="@7:")
    depends_on("py-pip", type=("build", "run"), when="@13:")
