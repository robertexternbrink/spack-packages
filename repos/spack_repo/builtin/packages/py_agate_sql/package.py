# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAgateSql(PythonPackage):
    """agate-sql adds SQL read/write support to agate."""

    homepage = "https://agate-sql.readthedocs.io/en/latest/"
    pypi = "agate-sql/agate-sql-0.5.4.tar.gz"

    license("MIT")

    version(
        "0.7.3",
        sha256="4c588a28e80bc625c7d5f915e8f8dff4900140a8a6d8a350a098a2ba9adf9d33",
        url="https://files.pythonhosted.org/packages/source/a/agate-sql/agate_sql-0.7.3.tar.gz",
    )
    version("0.5.4", sha256="9277490ba8b8e7c747a9ae3671f52fe486784b48d4a14e78ca197fb0e36f281b")

    depends_on("python@3.10:", type=("build", "run"), when="@0.7.3:")
    depends_on("py-setuptools", type="build")

    depends_on("py-agate@1.5.0:", type=("build", "run"))
    depends_on("py-six", type=("build", "run"), when="@:0.5.8")
    depends_on("py-sqlalchemy@1.0.8:", type=("build", "run"))
    depends_on("py-sqlalchemy@1.4:", type=("build", "run"), when="@0.6:")
    # Table.from_sql_query passes a string to Connection.execute, removed in SQLAlchemy 2.
    depends_on("py-sqlalchemy@:1", type=("build", "run"), when="@:0.7.3")
