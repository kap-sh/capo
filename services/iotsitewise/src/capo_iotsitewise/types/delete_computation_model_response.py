"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DeleteComputationModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotsitewise.types.computation_model_status


class DeleteComputationModelResponse(TypedDict, closed=True):
    computation_model_status: (
        "capo_iotsitewise.types.computation_model_status.ComputationModelStatus"
    )
    """<p>The status of the computation model. It contains a state (DELETING after successfully calling this operation) and any error messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteComputationModelResponse:
    out: DeleteComputationModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("computationModelStatus") is not None:
        import capo_iotsitewise.types.computation_model_status

        out["computation_model_status"] = (
            capo_iotsitewise.types.computation_model_status._deserialize_json(
                data["computationModelStatus"]
            )
        )
    else:
        raise DeserializationError(
            "DeleteComputationModelResponse.computation_model_status required"
        )
    return out
