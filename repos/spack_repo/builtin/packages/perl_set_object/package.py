# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlSetObject(PerlPackage):
    """Unordered collections (sets) of Perl Objects"""

    homepage = "https://metacpan.org/pod/Set::Object"
    url = "https://cpan.metacpan.org/authors/id/R/RU/RURBAN/Set-Object-1.42.tar.gz"

    maintainers("EbiArnie")

    version("2.0", sha256="98901feadd9fd23f6fefe4d6b907661218169f75bf0697bba3eb2ca18eab07bd")
    version("1.42", sha256="d18c5a8a233eabbd0206cf3da5b00fcdd7b37febf12a93dcc3d1c026e6fdec45")

    depends_on("c", type="build")
