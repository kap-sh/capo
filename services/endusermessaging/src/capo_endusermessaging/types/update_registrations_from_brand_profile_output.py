"""Generated from Smithy shape ``com.amazonaws.endusermessaging#UpdateRegistrationsFromBrandProfileOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.job_results


class UpdateRegistrationsFromBrandProfileOutput(TypedDict, closed=True):
    results: "capo_endusermessaging.types.job_results.JobResults"
    """<p>The results of the operation. Each result pairs a requested item with the asynchronous job that processes it.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRegistrationsFromBrandProfileOutput:
    out: UpdateRegistrationsFromBrandProfileOutput = {}  # type: ignore[typeddict-item]
    if data.get("results") is not None:
        import capo_endusermessaging.types.job_results

        out["results"] = capo_endusermessaging.types.job_results._deserialize_json(
            data["results"]
        )
    else:
        out["results"] = []
    return out
