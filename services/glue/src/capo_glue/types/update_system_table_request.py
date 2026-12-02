"""Generated from Smithy shape ``com.amazonaws.glue#UpdateSystemTableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.system_table_encryption_configuration
    import capo_glue.types.system_table_type
    import capo_glue.types.system_tables_configuration_map
    import capo_glue.types.table_action


class UpdateSystemTableRequest(TypedDict, closed=True):
    system_table_type: "capo_glue.types.system_table_type.SystemTableType"
    """<p>The type of the system table to update. Valid values are <code>GLUE_JOB_RUNS</code> and <code>GLUE_SESSIONS</code>.</p>"""
    action: "capo_glue.types.table_action.TableAction"
    """<p>The action to perform on the system table. Valid values are <code>ENABLE</code> and <code>DISABLE</code>.</p>"""
    encryption_configuration: NotRequired[
        "capo_glue.types.system_table_encryption_configuration.SystemTableEncryptionConfiguration"
    ]
    """<p>The encryption configuration to apply to the system table. This field is valid only when <code>Action</code> is <code>ENABLE</code>. If you don't specify it, the table is encrypted using <code>SSE_S3</code>.</p>"""
    additional_configuration: NotRequired[
        "capo_glue.types.system_tables_configuration_map.SystemTablesConfigurationMap"
    ]
    """<p>A map of additional configuration properties to apply to the system table.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: UpdateSystemTableRequest) -> dict:
    out: dict = {}
    out["SystemTableType"] = value["system_table_type"]
    out["Action"] = value["action"]
    if "encryption_configuration" in value:
        import capo_glue.types.system_table_encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_glue.types.system_table_encryption_configuration.serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    if "additional_configuration" in value:
        import capo_glue.types.system_tables_configuration_map

        out["AdditionalConfiguration"] = (
            capo_glue.types.system_tables_configuration_map.serialize_aws_json_1_1(
                value["additional_configuration"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> UpdateSystemTableRequest:
    out: UpdateSystemTableRequest = {}  # type: ignore[typeddict-item]
    if data.get("SystemTableType") is not None:
        out["system_table_type"] = data["SystemTableType"]
    else:
        out["system_table_type"] = ""
    if data.get("Action") is not None:
        out["action"] = data["Action"]
    else:
        out["action"] = ""
    if data.get("EncryptionConfiguration") is not None:
        import capo_glue.types.system_table_encryption_configuration

        out["encryption_configuration"] = (
            capo_glue.types.system_table_encryption_configuration.deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    if data.get("AdditionalConfiguration") is not None:
        import capo_glue.types.system_tables_configuration_map

        out["additional_configuration"] = (
            capo_glue.types.system_tables_configuration_map.deserialize_aws_json_1_1(
                data["AdditionalConfiguration"]
            )
        )
    return out
