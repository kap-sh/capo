"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetEventStreamRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class GetEventStreamRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    event_stream_name: "capo_customer_profiles.types.name.name"
    """<p>The name of the event stream provided during create operations.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetEventStreamRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetEventStreamRequest:
    out: GetEventStreamRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("EventStreamName") is not None:
        out["event_stream_name"] = data["EventStreamName"]
    else:
        out["event_stream_name"] = ""
    return out
