"""Generated from Smithy shape ``com.amazonaws.voiceid#JobProgress``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_voice_id.types.score


class JobProgress(TypedDict, closed=True):
    percent_complete: NotRequired["capo_voice_id.types.score.Score"]
    """<p>Shows the completed percentage of enrollment or registration requests listed in the input file.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> JobProgress:
    out: JobProgress = {}  # type: ignore[typeddict-item]
    if data.get("PercentComplete") is not None:
        out["percent_complete"] = data["PercentComplete"]
    return out
