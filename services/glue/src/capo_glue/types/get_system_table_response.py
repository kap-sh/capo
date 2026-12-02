"""Generated from Smithy shape ``com.amazonaws.glue#GetSystemTableResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.arn_string
    import capo_glue.types.generic_string
    import capo_glue.types.system_table_encryption_configuration
    import capo_glue.types.system_table_type
    import capo_glue.types.system_tables_configuration_map


class GetSystemTableResponse(TypedDict, closed=True):
    system_table_type: NotRequired["capo_glue.types.system_table_type.SystemTableType"]
    """<p>The type of the system table.</p>"""
    status: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>The current status of the system table. Valid values are:</p> <ul> <li> <p> <code>ENABLED</code> – The table has been enabled, but provisioning has not yet started.</p> </li> <li> <p> <code>IN_PROGRESS</code> – The table is being provisioned.</p> </li> <li> <p> <code>ACTIVE</code> – The table is provisioned and data is being published to it.</p> </li> <li> <p> <code>FAILED</code> – Provisioning failed. See <code>StatusDetails</code> for the reason.</p> </li> <li> <p> <code>INACTIVE</code> – The table is no longer receiving data.</p> </li> </ul>"""
    table_arn: NotRequired["capo_glue.types.arn_string.ArnString"]
    """<p>The Amazon Resource Name (ARN) of the system table. This field is not returned until the table has been provisioned.</p>"""
    status_details: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>Additional details about the status of the system table, such as the reason for a <code>FAILED</code> status.</p>"""
    encryption_configuration: NotRequired[
        "capo_glue.types.system_table_encryption_configuration.SystemTableEncryptionConfiguration"
    ]
    """<p>The encryption configuration of the system table.</p>"""
    additional_configuration: NotRequired[
        "capo_glue.types.system_tables_configuration_map.SystemTablesConfigurationMap"
    ]
    """<p>A map of additional configuration properties for the system table.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetSystemTableResponse) -> dict:
    out: dict = {}
    if "system_table_type" in value:
        out["SystemTableType"] = value["system_table_type"]
    if "status" in value:
        out["Status"] = value["status"]
    if "table_arn" in value:
        out["TableArn"] = value["table_arn"]
    if "status_details" in value:
        out["StatusDetails"] = value["status_details"]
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


def deserialize_aws_json_1_1(data: dict) -> GetSystemTableResponse:
    out: GetSystemTableResponse = {}  # type: ignore[typeddict-item]
    if data.get("SystemTableType") is not None:
        out["system_table_type"] = data["SystemTableType"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("TableArn") is not None:
        out["table_arn"] = data["TableArn"]
    if data.get("StatusDetails") is not None:
        out["status_details"] = data["StatusDetails"]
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
