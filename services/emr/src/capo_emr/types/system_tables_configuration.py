"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_tables_encryption_configuration
    import capo_emr.types.system_tables_platform
    import capo_emr.types.system_tables_selection


class SystemTablesConfiguration(TypedDict, closed=True):
    platform: NotRequired["capo_emr.types.system_tables_platform.SystemTablesPlatform"]
    """<p>The platform that the configuration applies to.</p>"""
    system_tables: NotRequired[
        "capo_emr.types.system_tables_selection.SystemTablesSelection"
    ]
    """<p>The system tables to enable for the platform.</p>"""
    encryption_configuration: NotRequired[
        "capo_emr.types.system_tables_encryption_configuration.SystemTablesEncryptionConfiguration"
    ]
    """<p>The encryption of the system tables. Valid only when <code>Mode</code> is <code>ALL</code>. System tables are shared across platforms, so a <code>KmsKeyArn</code> that you specify for any platform applies to every platform that the request enables, and all platforms that specify a key must use the same <code>KmsKeyArn</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SystemTablesConfiguration) -> dict:
    out: dict = {}
    if "platform" in value:
        import capo_emr.types.system_tables_platform

        out["Platform"] = capo_emr.types.system_tables_platform.serialize_aws_json_1_1(
            value["platform"]
        )
    if "system_tables" in value:
        import capo_emr.types.system_tables_selection

        out["SystemTables"] = (
            capo_emr.types.system_tables_selection.serialize_aws_json_1_1(
                value["system_tables"]
            )
        )
    if "encryption_configuration" in value:
        import capo_emr.types.system_tables_encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_emr.types.system_tables_encryption_configuration.serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SystemTablesConfiguration:
    out: SystemTablesConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Platform") is not None:
        import capo_emr.types.system_tables_platform

        out["platform"] = (
            capo_emr.types.system_tables_platform.deserialize_aws_json_1_1(
                data["Platform"]
            )
        )
    if data.get("SystemTables") is not None:
        import capo_emr.types.system_tables_selection

        out["system_tables"] = (
            capo_emr.types.system_tables_selection.deserialize_aws_json_1_1(
                data["SystemTables"]
            )
        )
    if data.get("EncryptionConfiguration") is not None:
        import capo_emr.types.system_tables_encryption_configuration

        out["encryption_configuration"] = (
            capo_emr.types.system_tables_encryption_configuration.deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    return out
