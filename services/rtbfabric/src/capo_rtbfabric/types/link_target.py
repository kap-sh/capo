"""Generated from Smithy shape ``com.amazonaws.rtbfabric#LinkTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.link_id


class LinkTarget(TypedDict, closed=True):
    link_id: "capo_rtbfabric.types.link_id.LinkId"
    """<p>The unique identifier of the link.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: LinkTarget) -> dict:
    out: dict = {}
    out["linkId"] = value["link_id"]
    return out


def deserialize_json(data: dict) -> LinkTarget:
    out: LinkTarget = {}  # type: ignore[typeddict-item]
    if data.get("linkId") is not None:
        out["link_id"] = data["linkId"]
    else:
        out["link_id"] = ""
    return out
