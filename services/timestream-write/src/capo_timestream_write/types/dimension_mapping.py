"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#DimensionMapping``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.schema_name


class DimensionMapping(TypedDict, closed=True):
    source_column: NotRequired["capo_timestream_write.types.schema_name.SchemaName"]
    """<p></p>"""
    destination_column: NotRequired[
        "capo_timestream_write.types.schema_name.SchemaName"
    ]
    """<p> </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DimensionMapping) -> dict:
    out: dict = {}
    if "source_column" in value:
        out["SourceColumn"] = value["source_column"]
    if "destination_column" in value:
        out["DestinationColumn"] = value["destination_column"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> DimensionMapping:
    out: DimensionMapping = {}  # type: ignore[typeddict-item]
    if data.get("SourceColumn") is not None:
        out["source_column"] = data["SourceColumn"]
    if data.get("DestinationColumn") is not None:
        out["destination_column"] = data["DestinationColumn"]
    return out
