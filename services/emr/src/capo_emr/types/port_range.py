"""Generated from Smithy shape ``com.amazonaws.emr#PortRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.port


class PortRange(TypedDict, closed=True):
    min_range: NotRequired["capo_emr.types.port.Port"]
    """<p>The smallest port number in a specified range of port numbers.</p>"""
    max_range: NotRequired["capo_emr.types.port.Port"]
    """<p>The smallest port number in a specified range of port numbers.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PortRange) -> dict:
    out: dict = {}
    if "min_range" in value:
        out["MinRange"] = value["min_range"]
    if "max_range" in value:
        out["MaxRange"] = value["max_range"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> PortRange:
    out: PortRange = {}  # type: ignore[typeddict-item]
    if data.get("MinRange") is not None:
        out["min_range"] = data["MinRange"]
    if data.get("MaxRange") is not None:
        out["max_range"] = data["MaxRange"]
    return out
