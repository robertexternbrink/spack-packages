# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlAcmeDamn(PerlPackage):
    """Acme::Damn provides a single routine, damn(), which takes a blessed
    reference (a Perl object), and unblesses it, to return the original
    reference."""

    homepage = "https://metacpan.org/pod/Acme::Damn"
    url = "https://cpan.metacpan.org/authors/id/I/IB/IBB/Acme-Damn-0.08.tar.gz"

    version(
        "0.09",
        sha256="0d3a67ddc7b16fd0199c29eb6d41aabc4ffda05931dee893a55dfe28c9e661e2",
        url="https://cpan.metacpan.org/authors/id/B/BR/BRTASTIC/Acme-Damn-0.09.tar.gz",
    )
    version("0.08", sha256="310d2d03ff912dcd42e4d946174099f41fe3a2dd57a497d6bd65baf1759b7e0e")
