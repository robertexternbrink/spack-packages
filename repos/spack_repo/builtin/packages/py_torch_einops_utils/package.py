# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTorchEinopsUtils(PythonPackage):
    """Tensor rearrangement utilities for PyTorch and einops."""

    homepage = "https://github.com/lucidrains/torch-einops-utils"
    pypi = "torch_einops_utils/torch_einops_utils-0.2.11.tar.gz"

    license("MIT")

    version("0.2.11", sha256="4c6b65e1152b7b65ef24239c1f183589b9ab5d90ad9e30f44557973bee92997e")

    depends_on("py-hatchling", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:")
        depends_on("py-einops@0.8.1:")
        depends_on("py-torch@2.5:")
