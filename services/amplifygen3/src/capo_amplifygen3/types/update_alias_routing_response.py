"""Generated from Smithy shape ``com.amazonaws.amplifygen3#UpdateAliasRoutingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.gradual_rollout_state


class UpdateAliasRoutingResponse(TypedDict, closed=True):
    gradual_rollout_state: NotRequired[
        "capo_amplifygen3.types.gradual_rollout_state.GradualRolloutState"
    ]
    """<p>The current state of the gradual rollout.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateAliasRoutingResponse) -> dict:
    out: dict = {}
    if "gradual_rollout_state" in value:
        import capo_amplifygen3.types.gradual_rollout_state

        out["GradualRolloutState"] = (
            capo_amplifygen3.types.gradual_rollout_state.serialize_json(
                value["gradual_rollout_state"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateAliasRoutingResponse:
    out: UpdateAliasRoutingResponse = {}  # type: ignore[typeddict-item]
    if data.get("GradualRolloutState") is not None:
        import capo_amplifygen3.types.gradual_rollout_state

        out["gradual_rollout_state"] = (
            capo_amplifygen3.types.gradual_rollout_state.deserialize_json(
                data["GradualRolloutState"]
            )
        )
    return out
