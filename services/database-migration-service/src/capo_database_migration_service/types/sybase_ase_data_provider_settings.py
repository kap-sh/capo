"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#SybaseAseDataProviderSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.boolean_optional
    import capo_database_migration_service.types.dms_ssl_mode_value
    import capo_database_migration_service.types.integer_optional
    import capo_database_migration_service.types.string


class SybaseAseDataProviderSettings(TypedDict, closed=True):
    server_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name of the SAP ASE server.</p>"""
    port: NotRequired[
        "capo_database_migration_service.types.integer_optional.IntegerOptional"
    ]
    """<p>The port value for the SAP ASE data provider.</p>"""
    database_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The database name on the SAP ASE data provider.</p>"""
    ssl_mode: NotRequired[
        "capo_database_migration_service.types.dms_ssl_mode_value.DmsSslModeValue"
    ]
    """<p>The SSL mode used to connect to the SAP ASE data provider. The default value is <code>none</code>.</p>"""
    encrypt_password: NotRequired[
        "capo_database_migration_service.types.boolean_optional.BooleanOptional"
    ]
    """<p>Specifies whether to encrypt the password when connecting to the Sybase ASE database. When set to true, the connection password is encrypted during transmission. Default is true.</p>"""
    certificate_arn: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the certificate used for SSL connection.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SybaseAseDataProviderSettings) -> dict:
    out: dict = {}
    if "server_name" in value:
        out["ServerName"] = value["server_name"]
    if "port" in value:
        out["Port"] = value["port"]
    if "database_name" in value:
        out["DatabaseName"] = value["database_name"]
    if "ssl_mode" in value:
        import capo_database_migration_service.types.dms_ssl_mode_value

        out["SslMode"] = (
            capo_database_migration_service.types.dms_ssl_mode_value._serialize_aws_json_1_1(
                value["ssl_mode"]
            )
        )
    if "encrypt_password" in value:
        out["EncryptPassword"] = value["encrypt_password"]
    if "certificate_arn" in value:
        out["CertificateArn"] = value["certificate_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SybaseAseDataProviderSettings:
    out: SybaseAseDataProviderSettings = {}  # type: ignore[typeddict-item]
    if data.get("ServerName") is not None:
        out["server_name"] = data["ServerName"]
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    if data.get("SslMode") is not None:
        import capo_database_migration_service.types.dms_ssl_mode_value

        out["ssl_mode"] = (
            capo_database_migration_service.types.dms_ssl_mode_value._deserialize_aws_json_1_1(
                data["SslMode"]
            )
        )
    if data.get("EncryptPassword") is not None:
        out["encrypt_password"] = data["EncryptPassword"]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    return out
