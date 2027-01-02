"""Generated from Smithy shape ``com.amazonaws.synthetics#CanaryStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.canary_state
    import capo_synthetics.types.canary_state_reason_code
    import capo_synthetics.types.string


class CanaryStatus(TypedDict, closed=True):
    state: NotRequired["capo_synthetics.types.canary_state.CanaryState"]
    """<p>The current state of the canary.</p>"""
    state_reason: NotRequired["capo_synthetics.types.string.String"]
    """<p>If the canary creation or update failed, this field provides details on the failure.</p>"""
    state_reason_code: NotRequired[
        "capo_synthetics.types.canary_state_reason_code.CanaryStateReasonCode"
    ]
    """<p>If the canary creation or update failed, this field displays the reason code.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CanaryStatus:
    out: CanaryStatus = {}  # type: ignore[typeddict-item]
    if data.get("State") is not None:
        import capo_synthetics.types.canary_state

        out["state"] = capo_synthetics.types.canary_state._deserialize_json(
            data["State"]
        )
    if data.get("StateReason") is not None:
        out["state_reason"] = data["StateReason"]
    if data.get("StateReasonCode") is not None:
        import capo_synthetics.types.canary_state_reason_code

        out["state_reason_code"] = (
            capo_synthetics.types.canary_state_reason_code._deserialize_json(
                data["StateReasonCode"]
            )
        )
    return out
