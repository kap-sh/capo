"""Generated from Smithy shape ``com.amazonaws.lambda#CheckpointDurableExecutionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_lambda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_lambda.types.checkpoint_token
    import capo_lambda.types.checkpoint_updated_execution_state


class CheckpointDurableExecutionResponse(TypedDict, closed=True):
    checkpoint_token: NotRequired["capo_lambda.types.checkpoint_token.CheckpointToken"]
    """<p>A new checkpoint token to use for the next checkpoint operation. This token replaces the one provided in the request and must be used for subsequent checkpoints to maintain proper ordering.</p>"""
    new_execution_state: "capo_lambda.types.checkpoint_updated_execution_state.CheckpointUpdatedExecutionState"
    """<p>Updated execution state information that includes any changes that occurred since the last checkpoint, such as completed callbacks or expired timers. This allows the SDK to update its internal state during replay.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CheckpointDurableExecutionResponse:
    out: CheckpointDurableExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("CheckpointToken") is not None:
        out["checkpoint_token"] = data["CheckpointToken"]
    if data.get("NewExecutionState") is not None:
        import capo_lambda.types.checkpoint_updated_execution_state

        out["new_execution_state"] = (
            capo_lambda.types.checkpoint_updated_execution_state._deserialize_json(
                data["NewExecutionState"]
            )
        )
    else:
        raise DeserializationError(
            "CheckpointDurableExecutionResponse.new_execution_state required"
        )
    return out


def _redact_sensitive(value: CheckpointDurableExecutionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "new_execution_state" in value:
        import capo_lambda.types.checkpoint_updated_execution_state

        out["new_execution_state"] = (
            capo_lambda.types.checkpoint_updated_execution_state._redact_sensitive(
                value["new_execution_state"]
            )
        )
    return out
