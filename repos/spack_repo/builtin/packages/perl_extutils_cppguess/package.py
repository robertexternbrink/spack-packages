# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlExtutilsCppguess(PerlPackage):
    """Select C++ compiler and linker options for Perl extension builds."""

    homepage = "https://metacpan.org/pod/ExtUtils::CppGuess"
    url = "https://cpan.metacpan.org/authors/id/E/ET/ETJ/ExtUtils-CppGuess-0.271.tar.gz"

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("0.271", sha256="4727cfe7da6aba9cdcc6bb9f899843844d8cfbb127f2d763b194c345f243ba43")

    depends_on("perl-capture-tiny", type=("run", "test"))
    depends_on("perl-module-build", type="test")
