# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlClone(PerlPackage):
    """Clone - recursively copy Perl datatypes"""

    homepage = "https://metacpan.org/pod/Clone"
    url = "https://cpan.metacpan.org/authors/id/A/AT/ATOOMIC/Clone-0.53.tar.gz"

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("0.53", sha256="2ca900d6806fa5df15d3a90cfe4c3551378cc6789fb272d51a8e5d527c89ea26")
    version(
        "0.46",
        sha256="aadeed5e4c8bd6bbdf68c0dd0066cb513e16ab9e5b4382dc4a0aafd55890697b",
        deprecated=True,
    )
    version(
        "0.41",
        sha256="e8c056dcf4bc8889079a09412af70194a54a269689ba72edcd91291a46a51518",
        deprecated=True,
    )

    depends_on("c", type="build")
    depends_on("perl-b-cow@0.004:", when="@0.45:", type="test")

    def url_for_version(self, version):
        if version < Version("0.43") or version == Version("0.46"):
            return f"https://cpan.metacpan.org/authors/id/G/GA/GARU/Clone-{version}.tar.gz"
        return super().url_for_version(version)
