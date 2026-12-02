"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeInboundConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.inbound_connector
    import capo_quicksight.types.status_code2


class DescribeInboundConnectorResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    inbound_connector: "capo_quicksight.types.inbound_connector.InboundConnector"
    """<p>The inbound connector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeInboundConnectorResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    import capo_quicksight.types.inbound_connector

    out["InboundConnector"] = capo_quicksight.types.inbound_connector.serialize_json(
        value["inbound_connector"]
    )
    return out


def deserialize_json(data: dict) -> DescribeInboundConnectorResponse:
    out: DescribeInboundConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("InboundConnector") is not None:
        import capo_quicksight.types.inbound_connector

        out["inbound_connector"] = (
            capo_quicksight.types.inbound_connector.deserialize_json(
                data["InboundConnector"]
            )
        )
    else:
        raise DeserializationError(
            "DescribeInboundConnectorResponse.inbound_connector required"
        )
    return out
