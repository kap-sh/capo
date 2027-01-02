"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#Tag``."""

from typing_extensions import NotRequired, TypedDict


class Tag(TypedDict, closed=True):
    key: NotRequired["str"]
    """<p>The key that's associated with the tag.</p>"""
    value: NotRequired["str"]
    """<p>The value that's associated with the tag.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Tag) -> dict:
    out: dict = {}
    if "key" in value:
        out["key"] = value["key"]
    if "value" in value:
        out["value"] = value["value"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> Tag:
    out: Tag = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
