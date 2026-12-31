# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RXlconnect(RPackage):
    """Excel Connector for R.

    Provides comprehensive functionality to read, write and format Excel
    data."""

    cran = "XLConnect"

    version("1.3.0", sha256="51250eb006b2ebdc24ac2330bd31aaa8b97b9ed579818f3d1813af7e70dae04b")
    with default_args(deprecated=True):
        version(
            "1.0.10", sha256="e3c267cb1e6a6fb3a9fb132e60649182ee7a28e4e9188c72786fb843aad6e2b4"
        )
        version("1.0.7", sha256="821dba231c3c3147455e7525119b51e5dc001984c638b7ce519d0974b32de677")
        version("1.0.6", sha256="b233b9f74d1464b78d5dd28bd8a1fa46ca6254518da2d3bda3c978a3f4aaa4f9")
        version("1.0.5", sha256="975c2ef57f28ccfac79ae5d285b7e82e60791fb121052616c10bc52e2bca16ad")
        version("1.0.1", sha256="927aa34a3c81c12bf156e55edca9e2f5186c31435cce23feda4b906d049d6e39")
        version(
            "0.2-15", sha256="26e1d8db65974719adbc25f1327c584003eb562dc1bb2121bffc2550cf3178b3"
        )
        version(
            "0.2-14", sha256="d1013ed26947572bad97d62a3d66346f74993cf96c6408d21d5b6ee567468819"
        )
        version(
            "0.2-12", sha256="500624f078fb27338aa91d8710daaf38633659a9b17f7cb713232a3d66f9f62c"
        )
        version(
            "0.2-11", sha256="17c5eddd00b933fd7a2ab9d942c813046d45f0af487f8d5b11011a004db69d0b"
        )

    # XLConnect downloads missing JARs when the namespace loads during installation.
    for _jar, _url, _sha256 in (
        (
            "poi-ooxml-full.jar",
            "https://repo1.maven.org/maven2/org/apache/poi/poi-ooxml-full/5.5.1/poi-ooxml-full-5.5.1.jar",
            "dbc7c6e6108ceb9f151c2fc866a2b287d48af3a10b05425da21315eec16ce022",
        ),
        (
            "poi-ooxml.jar",
            "https://repo1.maven.org/maven2/org/apache/poi/poi-ooxml/5.5.1/poi-ooxml-5.5.1.jar",
            "bd7be2fdfe3fd2c1684fa813351c2798fd636b44f6236e0674500d4f8ff1c2f9",
        ),
        (
            "poi.jar",
            "https://repo1.maven.org/maven2/org/apache/poi/poi/5.5.1/poi-5.5.1.jar",
            "6c52e876ca75775a11b56e4b36a7541f682827f56406725fcd87560b792ee3d8",
        ),
        (
            "commons-compress.jar",
            "https://repo1.maven.org/maven2/org/apache/commons/commons-compress/1.28.0/commons-compress-1.28.0.jar",
            "e1522945218456f3649a39bc4afd70ce4bd466221519dba7d378f2141a4642ca",
        ),
        (
            "commons-lang3-3.18.0.jar",
            "https://repo1.maven.org/maven2/org/apache/commons/commons-lang3/3.18.0/commons-lang3-3.18.0.jar",
            "4eeeae8d20c078abb64b015ec158add383ac581571cddc45c68f0c9ae0230720",
        ),
        (
            "xmlbeans.jar",
            "https://repo1.maven.org/maven2/org/apache/xmlbeans/xmlbeans/5.3.0/xmlbeans-5.3.0.jar",
            "6cc69da3b4d35b83c5e477cd4daba204e44109833e34af2b9a8a2c8788289917",
        ),
        (
            "commons-collections4.jar",
            "https://repo1.maven.org/maven2/org/apache/commons/commons-collections4/4.5.0/commons-collections4-4.5.0.jar",
            "00f93263c267be201b8ae521b44a7137271b16688435340bf629db1bac0a5845",
        ),
        (
            "commons-math3.jar",
            "https://repo1.maven.org/maven2/org/apache/commons/commons-math3/3.6.1/commons-math3-3.6.1.jar",
            "1e56d7b058d28b65abd256b8458e3885b674c1d588fa43cd7d1cbb9c7ef2b308",
        ),
        (
            "log4j-api.jar",
            "https://repo1.maven.org/maven2/org/apache/logging/log4j/log4j-api/2.24.3/log4j-api-2.24.3.jar",
            "5b4a0a0cd0e751ded431c162442bdbdd53328d1f8bb2bae5fc1bbeee0f66d80f",
        ),
        (
            "commons-codec-1.20.0.jar",
            "https://repo1.maven.org/maven2/commons-codec/commons-codec/1.20.0/commons-codec-1.20.0.jar",
            "6af66595f9f6a7bb58ce66518d6888d40b547c366d2262f06676eee19528ff66",
        ),
        (
            "commons-io-2.21.0.jar",
            "https://repo1.maven.org/maven2/commons-io/commons-io/2.21.0/commons-io-2.21.0.jar",
            "7d643a2afea8b058b762aa6fb90e5b256f6c729739f8b3784c3370ddc609e88d",
        ),
        (
            "SparseBitSet.jar",
            "https://repo1.maven.org/maven2/com/zaxxer/SparseBitSet/1.3/SparseBitSet-1.3.jar",
            "f76b85adb0c00721ae267b7cfde4da7f71d3121cc2160c9fc00c0c89f8c53c8a",
        ),
    ):
        resource(
            name=_jar,
            url=_url,
            sha256=_sha256,
            expand=False,
            destination="inst/java",
            placement={_url.rsplit("/", 1)[1]: _jar},
            when="@1.3.0",
        )

    depends_on("r+java", type=("build", "run"))
    depends_on("r@2.10.0:", type=("build", "run"))
    depends_on("r@3.6.0:", type=("build", "run"), when="@1.0.6:")
    depends_on("java@6:", type=("build", "link", "run"))
    with when("@1.0.1:"):
        depends_on("java@8:")
        depends_on("java@:11", when="@:1.0.1")
        depends_on("java@:15", when="@:1.0.3")
        depends_on("java@:16", when="@:1.0.4")
        depends_on("java@:17", when="@:1.0.5")
    depends_on("r-rjava", type=("build", "run"))
    depends_on("r-rjava@1.0-1:", type=("build", "run"), when="@1.0.6:")
    depends_on("r-xlconnectjars@0.2-9", type=("build", "run"), when="@0.2-11")
    depends_on("r-xlconnectjars@0.2-12", type=("build", "run"), when="@0.2-12")
    depends_on("r-xlconnectjars@0.2-14", type=("build", "run"), when="@0.2-14")
    depends_on("r-xlconnectjars@0.2-15", type=("build", "run"), when="@0.2-15")
