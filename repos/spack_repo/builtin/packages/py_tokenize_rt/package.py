# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTokenizeRt(PythonPackage):
    """A wrapper around the stdlib `tokenize` which roundtrips."""

    homepage = "https://github.com/asottile/tokenize-rt"
    pypi = "tokenize_rt/tokenize_rt-4.2.1.tar.gz"

    license("MIT")

    version("6.2.0", sha256="8439c042b330c553fdbe1758e4a05c0ed460dbbbb24a606f11f0dee75da4cad6")
    version("4.2.1", sha256="0d4f69026fed520f8a1e0103aa36c406ef4661417f20ca643f913e33531b3b94")

    depends_on("python@3.6.1:", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@6.2.0:")
    depends_on("py-setuptools", type="build")
