"""Generated from Smithy shape ``com.amazonaws.lightsail#ResourceRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.string


class ResourceRecord(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.string.string"]
    """<p>The name of the record.</p>"""
    type: NotRequired["capo_lightsail.types.string.string"]
    """<p>The DNS record type.</p>"""
    value: NotRequired["capo_lightsail.types.string.string"]
    """<p>The value for the DNS record.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceRecord:
    out: ResourceRecord = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
