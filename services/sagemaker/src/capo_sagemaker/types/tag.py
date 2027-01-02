"""Generated from Smithy shape ``com.amazonaws.sagemaker#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.tag_key
    import capo_sagemaker.types.tag_value


class Tag(TypedDict, closed=True):
    key: NotRequired["capo_sagemaker.types.tag_key.TagKey"]
    """<p>The tag key. Tag keys must be unique per resource.</p>"""
    value: NotRequired["capo_sagemaker.types.tag_value.TagValue"]
    """<p>The tag value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Tag) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Tag:
    out: Tag = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
