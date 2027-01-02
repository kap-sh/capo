"""Generated from Smithy shape ``com.amazonaws.xray#RetrievedService``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.links_list
    import capo_xray.types.service


class RetrievedService(TypedDict, closed=True):
    service: NotRequired["capo_xray.types.service.Service"]
    links: NotRequired["capo_xray.types.links_list.LinksList"]
    """<p> Relation between two 2 services. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RetrievedService:
    out: RetrievedService = {}  # type: ignore[typeddict-item]
    if data.get("Service") is not None:
        import capo_xray.types.service

        out["service"] = capo_xray.types.service._deserialize_json(data["Service"])
    if data.get("Links") is not None:
        import capo_xray.types.links_list

        out["links"] = capo_xray.types.links_list._deserialize_json(data["Links"])
    return out
