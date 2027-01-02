"""Generated from Smithy shape ``com.amazonaws.iotsitewise#UpdateComputationModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_status


class UpdateComputationModelResponse(TypedDict, closed=True):
    computation_model_status: (
        "capo_iotsitewise.types.computation_model_status.ComputationModelStatus"
    )
    """<p>The status of the computation model. It contains a state (UPDATING after successfully calling this operation) and an error message if any.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateComputationModelResponse:
    out: UpdateComputationModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("computationModelStatus") is not None:
        import capo_iotsitewise.types.computation_model_status

        out["computation_model_status"] = (
            capo_iotsitewise.types.computation_model_status._deserialize_json(
                data["computationModelStatus"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateComputationModelResponse.computation_model_status required"
        )
    return out
