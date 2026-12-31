# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlNumberFormat(PerlPackage):
    """Number::Format - Perl extension for formatting numbers"""

    homepage = "https://metacpan.org/pod/Number::Format"
    url = "https://cpan.metacpan.org/authors/id/W/WR/WRW/Number-Format-1.75.tar.gz"

    version("1.79", sha256="404b231709b28a41024ae76bedd349145da7e535f94c6013b6bb55eea383e1ad")
    version("1.75", sha256="82d659cb16461764fd44d11a9ce9e6a4f5e8767dc1069eb03467c6e55de257f3")

    depends_on("perl@5.12:", when="@1.78:", type=("build", "run"))

    def url_for_version(self, version):
        author = "R/RJ/RJBS" if version >= Version("1.76") else "W/WR/WRW"
        return f"https://cpan.metacpan.org/authors/id/{author}/Number-Format-{version}.tar.gz"
