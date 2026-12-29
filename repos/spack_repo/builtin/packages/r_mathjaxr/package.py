# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RMathjaxr(RPackage):
    """Using 'Mathjax' in Rd Files.

    Provides 'MathJax' and macros to enable its use within Rd files for
    rendering equations in the HTML help files."""

    cran = "mathjaxr"

    license("GPL-3.0-only")

    version("2.0-0", sha256="5edf7c410d02bf45747ac8ce5f11760190992c8b691e14260093068efb855dc3")
    version("1.6-0", sha256="ecc47607111b788d84789459af7f4f9102719f98640b7a23bd5a4eb1a6d3c179")
    version("1.4-0", sha256="ba57378236d593a39c5839054adc5473526de0c8f05b7eeb87c99438496ddc67")
    version("1.0-1", sha256="0d3d370c4d0c7c7c6d5541d4e0ae50170b4084ca8a66e8a43bd92c7d1c112148")
