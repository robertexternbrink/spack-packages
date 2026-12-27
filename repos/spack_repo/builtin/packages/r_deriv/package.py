# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RDeriv(RPackage):
    """Symbolic Differentiation.

    R-based solution for symbolic differentiation. It admits user-defined
    function as well as function substitution in arguments of functions to be
    differentiated. Some symbolic simplification is part of the work."""

    cran = "Deriv"

    version("4.3.6", sha256="8950065ee01803e936e4fa48b525bcff702ecc21f6dd41ab3e98e37fd9efeb9c")
    version("4.2.0", sha256="210394e7f90fe6fd943d37e8b1953c5a3c10c96fbdc5bbac7660aa9d112a1f63")
    version("4.1.3", sha256="dbdbf5ed8babf706373ae33a937d013c46110a490aa821bcd158a70f761d0f8c")
    version("4.1.2", sha256="c4b0c3f351f6df53778d48033460cf8674e7a7878fbc542085d66a9a78803ac9")

    depends_on("r-rcpp", type=("build", "run"), when="@4.3.0:")
    depends_on("r@4.5:", type=("build", "run"), when="@4.3.5:")
    depends_on("cxx", type="build", when="@4.3.0:")
