"""Generated from Smithy shape ``com.amazonaws.opensearch#DeregisterCapabilityResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.capability_status


class DeregisterCapabilityResponse(TypedDict, closed=True):
    status: NotRequired["capo_opensearch.types.capability_status.CapabilityStatus"]
    """<p>The status of the deregistration operation. Returns <code>deleting</code> when the capability is being removed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeregisterCapabilityResponse:
    out: DeregisterCapabilityResponse = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_opensearch.types.capability_status

        out["status"] = capo_opensearch.types.capability_status._deserialize_json(
            data["status"]
        )
    return out
