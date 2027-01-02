"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#InvalidSignal``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.fully_qualified_name
    import capo_iotfleetwise.types.string


class InvalidSignal(TypedDict, closed=True):
    name: NotRequired["capo_iotfleetwise.types.fully_qualified_name.FullyQualifiedName"]
    """<p>The name of the signal that isn't valid.</p>"""
    reason: NotRequired["capo_iotfleetwise.types.string.string"]
    """<p>A message about why the signal isn't valid.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> InvalidSignal:
    out: InvalidSignal = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
