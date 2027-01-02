"""Generated from Smithy shape ``com.amazonaws.continuum#SignalPreconditions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.signal_access_precondition
    import capo_continuum.types.signal_precondition


class SignalPreconditions(TypedDict, closed=True):
    reachable_from_attacker: NotRequired[
        "capo_continuum.types.signal_precondition.SignalPrecondition"
    ]
    """<p>One assessed precondition with the basis behind it.</p>"""
    configuration_needed: NotRequired[
        "capo_continuum.types.signal_precondition.SignalPrecondition"
    ]
    """<p>One assessed precondition with the basis behind it.</p>"""
    access_level: NotRequired[
        "capo_continuum.types.signal_access_precondition.SignalAccessPrecondition"
    ]
    """<p>The assessed access-level precondition with the basis behind it.</p>"""
    user_interaction_required: NotRequired[
        "capo_continuum.types.signal_precondition.SignalPrecondition"
    ]
    """<p>One assessed precondition with the basis behind it.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SignalPreconditions:
    out: SignalPreconditions = {}  # type: ignore[typeddict-item]
    if data.get("reachableFromAttacker") is not None:
        import capo_continuum.types.signal_precondition

        out["reachable_from_attacker"] = (
            capo_continuum.types.signal_precondition._deserialize_json(
                data["reachableFromAttacker"]
            )
        )
    if data.get("configurationNeeded") is not None:
        import capo_continuum.types.signal_precondition

        out["configuration_needed"] = (
            capo_continuum.types.signal_precondition._deserialize_json(
                data["configurationNeeded"]
            )
        )
    if data.get("accessLevel") is not None:
        import capo_continuum.types.signal_access_precondition

        out["access_level"] = (
            capo_continuum.types.signal_access_precondition._deserialize_json(
                data["accessLevel"]
            )
        )
    if data.get("userInteractionRequired") is not None:
        import capo_continuum.types.signal_precondition

        out["user_interaction_required"] = (
            capo_continuum.types.signal_precondition._deserialize_json(
                data["userInteractionRequired"]
            )
        )
    return out
