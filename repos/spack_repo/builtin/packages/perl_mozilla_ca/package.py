# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlMozillaCa(PerlPackage):
    """Mozilla's CA cert bundle in PEM format"""

    homepage = "https://metacpan.org/pod/Mozilla::CA"
    url = "https://cpan.metacpan.org/authors/id/L/LW/LWP/Mozilla-CA-20261204.tar.gz"

    license("MPL-2.0")

    version("20261204", sha256="f945bd61c5188c36587981d89884f3c4d0e77f5eba759372da405eae71755966")
    version("20160104", sha256="27a7069a243162b65ada4194ff9d21b6ebc304af723eb5d3972fb74c11b03f2a")

    def url_for_version(self, version):
        if version < Version("20221114"):
            return f"https://cpan.metacpan.org/authors/id/A/AB/ABH/Mozilla-CA-{version}.tar.gz"
        if version < Version("20230801"):
            return f"https://cpan.metacpan.org/authors/id/H/HA/HAARG/Mozilla-CA-{version}.tar.gz"
        return super().url_for_version(version)
