# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlDataUuid(PerlPackage):
    """Globally/Universally Unique Identifiers (GUIDs/UUIDs)"""

    homepage = "https://metacpan.org/pod/Data::UUID"
    url = "https://cpan.metacpan.org/authors/id/G/GT/GTERMARS/Data-UUID-1.227.tar.gz"

    maintainers("EbiArnie")

    license("BSD")

    version("1.227", sha256="95bda7276265f57bc48ffdeddec5ef28cd6f765e3a183757fa5f09f0ce6b98ac")
    version("1.226", sha256="093d57ffa0d411a94bafafae495697db26f5c9d0277198fe3f7cf2be22996453")

    depends_on("c", type="build")

    def url_for_version(self, version):
        if version < Version("1.227"):
            return f"https://cpan.metacpan.org/authors/id/R/RJ/RJBS/Data-UUID-{version}.tar.gz"
        return super().url_for_version(version)
