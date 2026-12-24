# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlIoSocketSsl(PerlPackage):
    """SSL sockets with IO::Socket interface"""

    homepage = "https://metacpan.org/dist/IO-Socket-SSL/view/lib/IO/Socket/SSL.pod"
    url = "http://search.cpan.org/CPAN/authors/id/S/SU/SULLR/IO-Socket-SSL-2.052.tar.gz"

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("2.099", sha256="a0be800ff4852b1567ee5500e772417ad7a360abff80c01b5b875c15d44be832")

    with default_args(deprecated=True):
        version("2.089", sha256="f683112c1642967e9149f51ad553eccd017833b2f22eb23a9055609d2e3a14d1")
        version("2.085", sha256="95b2f7c0628a7e246a159665fbf0620d0d7835e3a940f22d3fdd47c3aa799c2e")
        version("2.052", sha256="e4897a9b17cb18a3c44aa683980d52cef534cdfcb8063d6877c879bfa2f26673")

    # Upstream PublicSuffix fixes for CVE-2026-129891 and CVE-2026-129892.
    with when("@2.099"):
        patch(
            "https://github.com/noxxi/p5-io-socket-ssl/commit/6e756466cd7005bcdb2e0e18eb140f33a2355c78.patch?full_index=1",
            sha256="ca9c9efbaec281b9d3e9db425ca0832b26a12d2f7e8b910ae93c44ca9e76403b",
        )
        # The updated suffix list no longer has a wildcard rule for .bd.
        patch(
            "https://github.com/noxxi/p5-io-socket-ssl/commit/6182228f8fefc4edecd0caa9e60980ff42355a47.patch?full_index=1",
            sha256="7c5ee52dfec207d33b325ecff67dab3d2af85a57eea9dbd0e61a3b5ece5c6075",
        )

    depends_on("perl-net-ssleay", type=("build", "run"))

    def configure(self, spec, prefix):
        self.build_method = "Makefile.PL"
        self.build_executable = make
        # Should I do external tests?
        config_answers = ["n\n"]
        config_answers_filename = "spack-config.in"

        with open(config_answers_filename, "w") as f:
            f.writelines(config_answers)

        with open(config_answers_filename, "r") as f:
            perl("Makefile.PL", f"INSTALL_BASE={prefix}", input=f)
