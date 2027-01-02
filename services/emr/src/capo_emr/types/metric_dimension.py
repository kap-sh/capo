"""Generated from Smithy shape ``com.amazonaws.emr#MetricDimension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.string


class MetricDimension(TypedDict, closed=True):
    key: NotRequired["capo_emr.types.string.String"]
    """<p>The dimension name.</p>"""
    value: NotRequired["capo_emr.types.string.String"]
    """<p>The dimension value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricDimension) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> MetricDimension:
    out: MetricDimension = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
