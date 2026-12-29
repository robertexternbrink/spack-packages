# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDataclassesJson(PythonPackage):
    """Easily serialize dataclasses to and from JSON."""

    homepage = "https://github.com/lidatong/dataclasses-json"
    pypi = "dataclasses_json/dataclasses_json-0.5.12.tar.gz"

    license("MIT")

    version("0.6.7", sha256="b6b3e528266ea45b9535223bc53ca645f5208833c29229e847b3f26a1cc55fc0")
    version("0.5.12", sha256="70e28da52e36f4be6b724e1f1e77fbcd19e0e0a6bf9a4c4c6e5abf713d4dab5a")

    depends_on("python@3.7:3", type=("build", "run"))
    depends_on("python@:3.11", type=("build", "run"), when="@:0.5.13")
    depends_on("py-poetry-core@1.2:", type="build")
    depends_on("py-poetry-dynamic-versioning", type="build", when="@0.6:")
    depends_on("py-typing-inspect@0.4:0", type=("build", "run"))
    depends_on("py-marshmallow@3.18:3", type=("build", "run"))
