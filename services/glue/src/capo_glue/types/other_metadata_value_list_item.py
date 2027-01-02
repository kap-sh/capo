"""Generated from Smithy shape ``com.amazonaws.glue#OtherMetadataValueListItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.created_timestamp
    import capo_glue.types.metadata_value_string


class OtherMetadataValueListItem(TypedDict, closed=True):
    metadata_value: NotRequired[
        "capo_glue.types.metadata_value_string.MetadataValueString"
    ]
    """<p>The metadata key’s corresponding value for the other metadata belonging to the same metadata key.</p>"""
    created_time: NotRequired["capo_glue.types.created_timestamp.CreatedTimestamp"]
    """<p>The time at which the entry was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OtherMetadataValueListItem:
    out: OtherMetadataValueListItem = {}  # type: ignore[typeddict-item]
    if data.get("MetadataValue") is not None:
        out["metadata_value"] = data["MetadataValue"]
    if data.get("CreatedTime") is not None:
        out["created_time"] = data["CreatedTime"]
    return out
