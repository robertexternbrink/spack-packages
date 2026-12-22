# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyVectorQuantizePytorch(PythonPackage):
    """A vector quantization library originally transcribed
    from Deepmind's tensorflow implementation, made
    conveniently into a package. It uses exponential moving
    averages to update the dictionary."""

    homepage = "https://github.com/lucidrains/vector-quantize-pytorch"
    pypi = "vector_quantize_pytorch/vector_quantize_pytorch-0.3.9.tar.gz"

    license("MIT")

    version("1.34.5", sha256="f29733412a96922aa7de39cbede514204d29376ab259d8cef6e5319a10041d63")
    version("0.3.9", sha256="783ca76251299f0e3eb244062bc05c4416bb29157e57077e4a8969c5277f05ee")

    depends_on("py-setuptools", when="@:1.14.8", type="build")
    depends_on("py-hatchling", when="@1.14.9:", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:", when="@1.14.9:")
        depends_on("py-einops")
        depends_on("py-einops@0.6:", when="@1.0.4:")
        depends_on("py-einops@0.6.1:", when="@1.2.1:")
        depends_on("py-einops@0.7:", when="@1.9:")
        depends_on("py-einops@0.8:", when="@1.14.8:")
        depends_on("py-einx", when="@1.12.14:")
        depends_on("py-einx@0.1.3:", when="@1.12.17:")
        depends_on("py-einx@0.2:", when="@1.14.8:")
        depends_on("py-einx@0.2.2:", when="@1.14.9:")
        depends_on("py-einx@0.3:", when="@1.15.4:")
        depends_on("py-loguru", when="@1.31.6:")
        depends_on("py-torch")
        depends_on("py-torch@2:", when="@1.14.9:")
        depends_on("py-torch@2.4:", when="@1.26:")
        depends_on("py-torch-einops-utils@0.1.12:", when="@1.31.1:")
        depends_on("py-torch-einops-utils@0.1.42:", when="@1.32:")
