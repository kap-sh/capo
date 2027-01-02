"""Generated from Smithy shape ``com.amazonaws.route53#DeleteHostedZoneResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_route_53._protocol.xml import Element
from capo_route_53.errors import DeserializationError

if TYPE_CHECKING:
    import capo_route_53.types.change_info


class DeleteHostedZoneResponse(TypedDict, closed=True):
    change_info: "capo_route_53.types.change_info.ChangeInfo"
    """<p>A complex type that contains the ID, the status, and the date and time of a request to delete a hosted zone.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteHostedZoneResponse:
    out: DeleteHostedZoneResponse = {}  # type: ignore[typeddict-item]
    child_change_info = el.find("ChangeInfo")
    if child_change_info is not None:
        import capo_route_53.types.change_info

        out["change_info"] = capo_route_53.types.change_info._deserialize_xml(
            child_change_info
        )
    else:
        raise DeserializationError("DeleteHostedZoneResponse.change_info required")
    return out
