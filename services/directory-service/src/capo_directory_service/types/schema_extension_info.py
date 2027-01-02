"""Generated from Smithy shape ``com.amazonaws.directoryservice#SchemaExtensionInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.description
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.end_date_time
    import capo_directory_service.types.schema_extension_id
    import capo_directory_service.types.schema_extension_status
    import capo_directory_service.types.schema_extension_status_reason
    import capo_directory_service.types.start_date_time


class SchemaExtensionInfo(TypedDict, closed=True):
    directory_id: NotRequired["capo_directory_service.types.directory_id.DirectoryId"]
    """<p>The identifier of the directory to which the schema extension is applied.</p>"""
    schema_extension_id: NotRequired[
        "capo_directory_service.types.schema_extension_id.SchemaExtensionId"
    ]
    """<p>The identifier of the schema extension.</p>"""
    description: NotRequired["capo_directory_service.types.description.Description"]
    """<p>A description of the schema extension.</p>"""
    schema_extension_status: NotRequired[
        "capo_directory_service.types.schema_extension_status.SchemaExtensionStatus"
    ]
    """<p>The current status of the schema extension.</p>"""
    schema_extension_status_reason: NotRequired[
        "capo_directory_service.types.schema_extension_status_reason.SchemaExtensionStatusReason"
    ]
    """<p>The reason for the <code>SchemaExtensionStatus</code>.</p>"""
    start_date_time: NotRequired[
        "capo_directory_service.types.start_date_time.StartDateTime"
    ]
    """<p>The date and time that the schema extension started being applied to the directory.</p>"""
    end_date_time: NotRequired["capo_directory_service.types.end_date_time.EndDateTime"]
    """<p>The date and time that the schema extension was completed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SchemaExtensionInfo:
    out: SchemaExtensionInfo = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("SchemaExtensionId") is not None:
        out["schema_extension_id"] = data["SchemaExtensionId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("SchemaExtensionStatus") is not None:
        import capo_directory_service.types.schema_extension_status

        out["schema_extension_status"] = (
            capo_directory_service.types.schema_extension_status._deserialize_aws_json_1_1(
                data["SchemaExtensionStatus"]
            )
        )
    if data.get("SchemaExtensionStatusReason") is not None:
        out["schema_extension_status_reason"] = data["SchemaExtensionStatusReason"]
    if data.get("StartDateTime") is not None:
        import capo_directory_service.types.start_date_time

        out["start_date_time"] = (
            capo_directory_service.types.start_date_time._deserialize_aws_json_1_1(
                data["StartDateTime"]
            )
        )
    if data.get("EndDateTime") is not None:
        import capo_directory_service.types.end_date_time

        out["end_date_time"] = (
            capo_directory_service.types.end_date_time._deserialize_aws_json_1_1(
                data["EndDateTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SchemaExtensionInfo:
    out: SchemaExtensionInfo = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("SchemaExtensionId") is not None:
        out["schema_extension_id"] = data["SchemaExtensionId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("SchemaExtensionStatus") is not None:
        import capo_directory_service.types.schema_extension_status

        out["schema_extension_status"] = (
            capo_directory_service.types.schema_extension_status._deserialize_cbor(
                data["SchemaExtensionStatus"]
            )
        )
    if data.get("SchemaExtensionStatusReason") is not None:
        out["schema_extension_status_reason"] = data["SchemaExtensionStatusReason"]
    if data.get("StartDateTime") is not None:
        import capo_directory_service.types.start_date_time

        out["start_date_time"] = (
            capo_directory_service.types.start_date_time._deserialize_cbor(
                data["StartDateTime"]
            )
        )
    if data.get("EndDateTime") is not None:
        import capo_directory_service.types.end_date_time

        out["end_date_time"] = (
            capo_directory_service.types.end_date_time._deserialize_cbor(
                data["EndDateTime"]
            )
        )
    return out
