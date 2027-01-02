"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskHeader``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.string


class MskHeader(TypedDict, closed=True):
    key: "capo_eventbridgev2.types.string.String"
    """<p>The header key. Accepts a literal or a JSONata expression.</p>"""
    value: NotRequired["capo_eventbridgev2.types.string.String"]
    """<p>The header value. Accepts a literal or a JSONata expression.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MskHeader) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_cbor(data: dict) -> MskHeader:
    out: MskHeader = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
