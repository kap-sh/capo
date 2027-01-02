"""Generated from Smithy shape ``com.amazonaws.glue#MetadataInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.created_timestamp
    import capo_glue.types.metadata_value_string
    import capo_glue.types.other_metadata_value_list


class MetadataInfo(TypedDict, closed=True):
    metadata_value: NotRequired[
        "capo_glue.types.metadata_value_string.MetadataValueString"
    ]
    """<p>The metadata key’s corresponding value.</p>"""
    created_time: NotRequired["capo_glue.types.created_timestamp.CreatedTimestamp"]
    """<p>The time at which the entry was created.</p>"""
    other_metadata_value_list: NotRequired[
        "capo_glue.types.other_metadata_value_list.OtherMetadataValueList"
    ]
    """<p>Other metadata belonging to the same metadata key.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetadataInfo:
    out: MetadataInfo = {}  # type: ignore[typeddict-item]
    if data.get("MetadataValue") is not None:
        out["metadata_value"] = data["MetadataValue"]
    if data.get("CreatedTime") is not None:
        out["created_time"] = data["CreatedTime"]
    if data.get("OtherMetadataValueList") is not None:
        import capo_glue.types.other_metadata_value_list

        out["other_metadata_value_list"] = (
            capo_glue.types.other_metadata_value_list._deserialize_aws_json_1_1(
                data["OtherMetadataValueList"]
            )
        )
    return out
