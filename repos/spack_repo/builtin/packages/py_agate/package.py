# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAgate(PythonPackage):
    """agate is a Python data analysis library that is optimized for humans
    instead of machines. It is an alternative to numpy and pandas that solves
    real-world problems with readable code."""

    homepage = "https://agate.readthedocs.io/en/latest/"
    pypi = "agate/agate-1.6.1.tar.gz"

    license("MIT")

    version("1.14.2", sha256="7f29841c39d84b1de7fde762b8d792085371515324f3a01413b20f810398225b")
    version("1.6.1", sha256="c93aaa500b439d71e4a5cf088d0006d2ce2c76f1950960c8843114e5f361dfd3")

    depends_on("python@3.10:", type=("build", "run"), when="@1.14:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@61:", type="build", when="@1.14.1:")

    depends_on("py-babel@2.0:", type=("build", "run"))
    # Older Number parsers expect a flat locale.number_symbols mapping.
    depends_on("py-babel@:2.13", type=("build", "run"), when="@:1.9.0")
    depends_on("py-isodate@0.5.4:", type=("build", "run"))
    depends_on("py-leather@0.3.2:", type=("build", "run"))
    depends_on("py-parsedatetime@2.1:", type=("build", "run"))
    # parsedatetime 2.5 raises KeyError in the date parser.
    depends_on("py-parsedatetime@:2.4,2.6:", type=("build", "run"), when="@1.6.3:")
    depends_on("py-python-slugify@1.2.1:", type=("build", "run"))
    depends_on("py-pytimeparse@1.1.5:", type=("build", "run"))
    depends_on("py-six@1.9.0:", type=("build", "run"), when="@:1.6")
    depends_on("py-tzdata@2023.3:", type=("build", "run"), when="@1.8: platform=windows")

    # Python 3.10 removed the collections aliases used by Agate's sequence types.
    patch(
        "https://github.com/wireservice/agate/commit/1ba2a8d5dda0524f8830c669c533eb300e98564c.patch?full_index=1",
        sha256="edc29017083d7ab75f66e55098460c04b7f23cfd62e8b3180fe7ba109e0e2dc7",
        when="@1.6.1",
    )
