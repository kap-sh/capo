"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteEventTriggerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class DeleteEventTriggerRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    event_trigger_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the event trigger.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteEventTriggerRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteEventTriggerRequest:
    out: DeleteEventTriggerRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("EventTriggerName") is not None:
        out["event_trigger_name"] = data["EventTriggerName"]
    else:
        out["event_trigger_name"] = ""
    return out
