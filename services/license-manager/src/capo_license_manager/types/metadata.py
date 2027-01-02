"""Generated from Smithy shape ``com.amazonaws.licensemanager#Metadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager.types.string


class Metadata(TypedDict, closed=True):
    name: NotRequired["capo_license_manager.types.string.String"]
    """<p>The key name.</p>"""
    value: NotRequired["capo_license_manager.types.string.String"]
    """<p>The value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Metadata) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Metadata:
    out: Metadata = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
