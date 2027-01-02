"""Generated from Smithy shape ``com.amazonaws.licensemanager#Tag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.string


class Tag(TypedDict, closed=True):
    key: NotRequired["capo_license_manager.types.string.String"]
    """<p>The tag key.</p>"""
    value: NotRequired["capo_license_manager.types.string.String"]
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
