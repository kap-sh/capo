"""Generated from Smithy shape ``com.amazonaws.emr#SystemTablesConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.system_table_list
    import capo_emr.types.system_tables_encryption_configuration
    import capo_emr.types.system_tables_platform
    import capo_emr.types.system_tables_selection


class SystemTablesConfigurationSummary(TypedDict, closed=True):
    platform: NotRequired["capo_emr.types.system_tables_platform.SystemTablesPlatform"]
    """<p>The platform that the configuration applies to.</p>"""
    system_tables: NotRequired[
        "capo_emr.types.system_tables_selection.SystemTablesSelection"
    ]
    """<p>The system tables that are enabled for the platform. <code>Mode</code> is <code>ALL</code> when the platform's tables are enabled and <code>NONE</code> otherwise.</p>"""
    encryption_configuration: NotRequired[
        "capo_emr.types.system_tables_encryption_configuration.SystemTablesEncryptionConfiguration"
    ]
    """<p>The encryption of the system tables. Present only when the tables are encrypted with a customer managed KMS key.</p>"""
    tables: NotRequired["capo_emr.types.system_table_list.SystemTableList"]
    """<p>The status of each system table type for the platform, including table types that the platform doesn't enable.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SystemTablesConfigurationSummary) -> dict:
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
    if "tables" in value:
        import capo_emr.types.system_table_list

        out["Tables"] = capo_emr.types.system_table_list.serialize_aws_json_1_1(
            value["tables"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> SystemTablesConfigurationSummary:
    out: SystemTablesConfigurationSummary = {}  # type: ignore[typeddict-item]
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
    if data.get("Tables") is not None:
        import capo_emr.types.system_table_list

        out["tables"] = capo_emr.types.system_table_list.deserialize_aws_json_1_1(
            data["Tables"]
        )
    return out
