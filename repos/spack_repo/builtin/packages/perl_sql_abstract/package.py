# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlSqlAbstract(PerlPackage):
    """Generate SQL from Perl data structures"""

    homepage = "https://metacpan.org/pod/SQL::Abstract"
    url = "https://cpan.metacpan.org/authors/id/G/GE/GETTY/SQL-Abstract-2.000004.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("2.000004", sha256="0d9b6c17a718394f287883f01afafea1d997c9f07346214be5952fe6a223e7b2")
    version(
        "2.000001",
        sha256="35a642662c349420d44be6e0ef7d8765ea743eb12ad14399aa3a232bb94e6e9a",
        deprecated=True,
    )

    depends_on("perl@5.6.0:", type=("build", "link", "run", "test"))
    depends_on("perl-data-dumper-concise", type=("build", "test"))
    depends_on("perl-hash-merge@0.12:", type=("build", "run", "test"))
    depends_on("perl-moo@2.000001:", type=("build", "run", "test"))
    depends_on("perl-mro-compat@0.12:", type=("build", "run", "test"))
    depends_on("perl-sub-quote@2.000001:", type=("build", "run", "test"))
    depends_on("perl-test-deep@0.101:", type=("build", "run", "test"))
    depends_on("perl-test-exception@0.31:", type=("build", "test"))
    depends_on("perl-test-warn", type=("build", "test"))

    def url_for_version(self, version):
        if version < Version("2.000002"):
            return (
                f"https://cpan.metacpan.org/authors/id/M/MS/MSTROUT/SQL-Abstract-{version}.tar.gz"
            )
        return super().url_for_version(version)
