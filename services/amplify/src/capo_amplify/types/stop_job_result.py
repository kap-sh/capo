"""Generated from Smithy shape ``com.amazonaws.amplify#StopJobResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amplify.errors import DeserializationError

if TYPE_CHECKING:
    import capo_amplify.types.job_summary


class StopJobResult(TypedDict, closed=True):
    job_summary: "capo_amplify.types.job_summary.JobSummary"
    """<p> The summary for the job. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StopJobResult:
    out: StopJobResult = {}  # type: ignore[typeddict-item]
    if data.get("jobSummary") is not None:
        import capo_amplify.types.job_summary

        out["job_summary"] = capo_amplify.types.job_summary._deserialize_json(
            data["jobSummary"]
        )
    else:
        raise DeserializationError("StopJobResult.job_summary required")
    return out
