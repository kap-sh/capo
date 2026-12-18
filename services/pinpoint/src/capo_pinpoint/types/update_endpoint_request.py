"""Generated from Smithy shape ``com.amazonaws.pinpoint#UpdateEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.endpoint_request


class UpdateEndpointRequest(TypedDict, closed=True):
    application_id: "capo_pinpoint.types.__string.__string"
    """<p>The unique identifier for the application. This identifier is displayed as the <b>Project ID</b> on the Amazon Pinpoint console.</p>"""
    endpoint_id: "capo_pinpoint.types.__string.__string"
    """<p>The case insensitive unique identifier for the endpoint. The identifier can't contain <code>$</code>, <code>{</code> or <code>}</code>.</p>"""
    endpoint_request: NotRequired[
        "capo_pinpoint.types.endpoint_request.EndpointRequest"
    ]


# --- restJson1 ser/de ---
def serialize_json(value: UpdateEndpointRequest) -> dict:
    out: dict = {}
    if "endpoint_request" in value:
        import capo_pinpoint.types.endpoint_request

        out["EndpointRequest"] = capo_pinpoint.types.endpoint_request.serialize_json(
            value["endpoint_request"]
        )
    return out


def deserialize_json(data: dict) -> UpdateEndpointRequest:
    out: UpdateEndpointRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    else:
        out["endpoint_id"] = ""
    if data.get("EndpointRequest") is not None:
        import capo_pinpoint.types.endpoint_request

        out["endpoint_request"] = capo_pinpoint.types.endpoint_request.deserialize_json(
            data["EndpointRequest"]
        )
    return out
