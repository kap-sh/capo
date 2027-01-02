"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ComputationModelStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_state
    import capo_iotsitewise.types.error_details


class ComputationModelStatus(TypedDict, closed=True):
    state: "capo_iotsitewise.types.computation_model_state.ComputationModelState"
    """<p>The current state of the computation model.</p>"""
    error: NotRequired["capo_iotsitewise.types.error_details.ErrorDetails"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComputationModelStatus:
    out: ComputationModelStatus = {}  # type: ignore[typeddict-item]
    if data.get("state") is not None:
        import capo_iotsitewise.types.computation_model_state

        out["state"] = capo_iotsitewise.types.computation_model_state._deserialize_json(
            data["state"]
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_iotsitewise.types.computation_model_state.ComputationModelState", ""
        )
    if data.get("error") is not None:
        import capo_iotsitewise.types.error_details

        out["error"] = capo_iotsitewise.types.error_details._deserialize_json(
            data["error"]
        )
    return out
