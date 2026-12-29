# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlSetIntervaltree(PerlPackage):
    """Set::IntervalTree uses Interval Trees to store and efficiently look up
    ranges using a range-based lookup."""

    homepage = "https://metacpan.org/release/Set-IntervalTree"
    url = "https://cpan.metacpan.org/authors/id/B/BE/BENBOOTH/Set-IntervalTree-0.10.tar.gz"

    version(
        "0.12",
        sha256="6fd4000e4022968e2ce5b83c07b189219ef1925ecb72977b52a6f7d76adbc349",
        url="https://cpan.metacpan.org/authors/id/S/SL/SLOYD/Set-IntervalTree-0.12.tar.gz",
    )
    version("0.10", sha256="e3bd9ccf0d074b5f879eef1ed88254983697bf83d02744fce62150ee46553ebc")

    depends_on("cxx", type="build")  # generated

    depends_on("perl-extutils-cppguess", type="build", when="@0.11:")
    depends_on("perl-extutils-makemaker", type="build")
