"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetLookupResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_cloudwatchomni.types.arn
    import capo_cloudwatchomni.types.kms_key_arn
    import capo_cloudwatchomni.types.lookup_column_list
    import capo_cloudwatchomni.types.lookup_description
    import capo_cloudwatchomni.types.lookup_name


class GetLookupResponse(TypedDict, closed=True):
    name: "capo_cloudwatchomni.types.lookup_name.LookupName"
    """The name of the lookup table."""
    arn: "capo_cloudwatchomni.types.arn.Arn"
    """The ARN of the lookup table."""
    description: NotRequired[
        "capo_cloudwatchomni.types.lookup_description.LookupDescription"
    ]
    """The description of the lookup table."""
    columns: "capo_cloudwatchomni.types.lookup_column_list.LookupColumnList"
    """The column names, in header order."""
    row_count: "int"
    """The number of data rows, excluding the CSV header record."""
    size_bytes: "int"
    """The size in bytes of the CSV content the table was last written from."""
    kms_key_arn: NotRequired["capo_cloudwatchomni.types.kms_key_arn.KmsKeyArn"]
    """The ARN of the customer managed KMS key the lookup table's content is encrypted with, if one was supplied when the table was created."""
    created_at: "datetime.datetime"
    """The timestamp when the lookup table was created."""
    updated_at: "datetime.datetime"
    """The timestamp when the lookup table's content was last written."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetLookupResponse) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["arn"] = value["arn"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_cloudwatchomni.types.lookup_column_list

    out["columns"] = capo_cloudwatchomni.types.lookup_column_list.serialize_cbor(
        value["columns"]
    )
    out["rowCount"] = value["row_count"]
    out["sizeBytes"] = value["size_bytes"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    import capo_cloudwatchomni.types._prelude.timestamp

    out["createdAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_cloudwatchomni.types._prelude.timestamp

    out["updatedAt"] = capo_cloudwatchomni.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> GetLookupResponse:
    out: GetLookupResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("columns") is not None:
        import capo_cloudwatchomni.types.lookup_column_list

        out["columns"] = capo_cloudwatchomni.types.lookup_column_list.deserialize_cbor(
            data["columns"]
        )
    else:
        out["columns"] = []
    if data.get("rowCount") is not None:
        out["row_count"] = data["rowCount"]
    else:
        out["row_count"] = 0
    if data.get("sizeBytes") is not None:
        out["size_bytes"] = data["sizeBytes"]
    else:
        out["size_bytes"] = 0
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    if data.get("createdAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["created_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_cloudwatchomni.types._prelude.timestamp

        out["updated_at"] = (
            capo_cloudwatchomni.types._prelude.timestamp.deserialize_cbor(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
