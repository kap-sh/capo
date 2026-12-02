"""Generated from Smithy shape ``com.amazonaws.kafka#FindingRemediation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.__string_max2048


class FindingRemediation(TypedDict, closed=True):
    action: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The recommended action to resolve this finding.</p>"""
    documentation_url: NotRequired["capo_kafka.types.__string_max2048.__stringMax2048"]
    """<p>A link to documentation with more detail about this finding and how to resolve it.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: FindingRemediation) -> dict:
    out: dict = {}
    if "action" in value:
        out["action"] = value["action"]
    if "documentation_url" in value:
        out["documentationUrl"] = value["documentation_url"]
    return out


def deserialize_json(data: dict) -> FindingRemediation:
    out: FindingRemediation = {}  # type: ignore[typeddict-item]
    if data.get("action") is not None:
        out["action"] = data["action"]
    if data.get("documentationUrl") is not None:
        out["documentation_url"] = data["documentationUrl"]
    return out
