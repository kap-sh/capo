"""Generated from Smithy shape ``com.amazonaws.amplify#GetJobResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amplify.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplify.types.job


class GetJobResult(TypedDict, closed=True):
    job: "capo_amplify.types.job.Job"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetJobResult:
    out: GetJobResult = {}  # type: ignore[typeddict-item]
    if data.get("job") is not None:
        import capo_amplify.types.job

        out["job"] = capo_amplify.types.job._deserialize_json(data["job"])
    else:
        raise DeserializationError("GetJobResult.job required")
    return out
