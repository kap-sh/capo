"""Generated from Smithy shape ``com.amazonaws.ecr#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.tag_key
    import capo_ecr.types.tag_value


class Tag(TypedDict, closed=True):
    key: "capo_ecr.types.tag_key.TagKey"
    """<p>One part of a key-value pair that make up a tag. A <code>key</code> is a general label that acts like a category for more specific tag values.</p>"""
    value: "capo_ecr.types.tag_value.TagValue"
    """<p>A <code>value</code> acts as a descriptor within a tag category (key).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Tag) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Tag:
    out: Tag = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    return out
