"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceReference``."""

from typing_extensions import NotRequired, TypedDict


class ServiceReference(TypedDict, closed=True):
    service_id: NotRequired["str"]
    """<p>The identifier of the referenced service.</p>"""
    service_name: NotRequired["str"]
    """<p>The name of the referenced service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceReference:
    out: ServiceReference = {}  # type: ignore[typeddict-item]
    if data.get("serviceId") is not None:
        out["service_id"] = data["serviceId"]
    if data.get("serviceName") is not None:
        out["service_name"] = data["serviceName"]
    return out
