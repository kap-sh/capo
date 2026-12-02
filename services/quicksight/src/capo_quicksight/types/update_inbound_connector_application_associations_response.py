"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateInboundConnectorApplicationAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code2


class UpdateInboundConnectorApplicationAssociationsResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(
    value: UpdateInboundConnectorApplicationAssociationsResponse,
) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    return out


def deserialize_json(
    data: dict,
) -> UpdateInboundConnectorApplicationAssociationsResponse:
    out: UpdateInboundConnectorApplicationAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    return out
