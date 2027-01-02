"""Generated from Smithy shape ``com.amazonaws.opensearch#CapabilityFailure``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.capability_failure_details
    import capo_opensearch.types.capability_failure_reason


class CapabilityFailure(TypedDict, closed=True):
    reason: NotRequired[
        "capo_opensearch.types.capability_failure_reason.CapabilityFailureReason"
    ]
    """<p>The reason for the capability failure. Possible values: <code>KMS_KEY_INSUFFICIENT_PERMISSION</code>.</p>"""
    details: NotRequired[
        "capo_opensearch.types.capability_failure_details.CapabilityFailureDetails"
    ]
    """<p>Additional details about the capability failure.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CapabilityFailure:
    out: CapabilityFailure = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        import capo_opensearch.types.capability_failure_reason

        out["reason"] = (
            capo_opensearch.types.capability_failure_reason._deserialize_json(
                data["reason"]
            )
        )
    if data.get("details") is not None:
        out["details"] = data["details"]
    return out
