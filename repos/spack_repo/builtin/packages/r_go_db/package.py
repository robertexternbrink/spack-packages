# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RGoDb(RPackage):
    """A set of annotation maps describing the entire Gene Ontology.

    A set of annotation maps describing the entire Gene
    Ontology assembled using data from GO."""

    bioc = "GO.db"

    version("3.24.0", sha256="ef235f7cc8f29295ab85d137eef47c01dc51eefd07a5dc428d887fe55b9a53bf")
    version("3.21.0", sha256="77e9e35350924fee8a096de94833c4cd25b2b997c3062c5b5f9c1070f1d7a054")
    version("3.20.0", sha256="ff968e338624697f33cc318de6af34d684c88ed019107aeebb071f6564e110dc")
    version("3.19.1", sha256="0f6e6045e5cce6c842ad2ca73a13573b6838ed38f71661dd99d127033c993ba5")
    version("3.18.0", sha256="f580341e7fd19efa3e5789b993dd8ef0cf813a45c49a647a173c6f49c451d87e")
    version("3.17.0", sha256="5dbe48060813c8c39a725b34d9c793ca76ef8e568fdc49f96f4a4bd8ba30401c")
    version("3.16.0", sha256="4652812d8ba380aeeb9b136efbc9365156397eec99c5ca36cfb8294139493b8e")
    version("3.15.0", sha256="bac91d73c57f206fa5bc4a501a2aaf61b365cf411181ce44353370cdbc132d99")
    version("3.14.0", sha256="45d0a681a662667d45b2472d160b72f7058ad0a28dd0ca24742e11ddfd87d8e7")
    version("3.12.1", sha256="e0316959d3d32096f9432c897413dff74fce53e15ead7917a7724467d971dab9")
    version("3.4.1", sha256="2fc2048e9d26edb98e35e4adc4d18c6df54f44836b5cc4a482d36ed99e058cc1")

    depends_on("r@2.7.0:", type=("build", "run"))

    depends_on("r-annotationdbi@1.75.2:", type=("build", "run"), when="@3.24.0:")
    depends_on("r-annotationdbi@1.69.0:", type=("build", "run"), when="@3.21.0:")
    depends_on("r-annotationdbi@1.67.0:", type=("build", "run"), when="@3.20.0:")
    depends_on("r-annotationdbi@1.65.2:", type=("build", "run"), when="@3.19.1:")
    depends_on("r-annotationdbi@1.63.2:", type=("build", "run"), when="@3.18.0:")
    depends_on("r-annotationdbi@1.61.0:", type=("build", "run"), when="@3.17.0:")
    depends_on("r-annotationdbi@1.59.1:", type=("build", "run"), when="@3.16.0:")
    depends_on("r-annotationdbi@1.57.1:", type=("build", "run"), when="@3.15.0:")
    depends_on("r-annotationdbi@1.55.1:", type=("build", "run"), when="@3.14.0:")
    depends_on("r-annotationdbi@1.51.3:", type=("build", "run"), when="@3.12.1:")
    depends_on("r-annotationdbi@1.37.4:", type=("build", "run"))

    def url_for_version(self, version):
        # Bioconductor 3.5 shipped GO.db 3.4.1.
        release = "3.5" if version == Version("3.4.1") else version[:2]
        return f"https://bioconductor.org/packages/{release}/data/annotation/src/contrib/GO.db_{version}.tar.gz"
