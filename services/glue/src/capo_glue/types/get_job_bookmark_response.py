"""Generated from Smithy shape ``com.amazonaws.glue#GetJobBookmarkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.job_bookmark_entry


class GetJobBookmarkResponse(TypedDict, closed=True):
    job_bookmark_entry: NotRequired[
        "capo_glue.types.job_bookmark_entry.JobBookmarkEntry"
    ]
    """<p>A structure that defines a point that a job can resume processing.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetJobBookmarkResponse:
    out: GetJobBookmarkResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobBookmarkEntry") is not None:
        import capo_glue.types.job_bookmark_entry

        out["job_bookmark_entry"] = (
            capo_glue.types.job_bookmark_entry._deserialize_aws_json_1_1(
                data["JobBookmarkEntry"]
            )
        )
    return out
