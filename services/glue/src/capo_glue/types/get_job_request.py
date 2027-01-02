"""Generated from Smithy shape ``com.amazonaws.glue#GetJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.name_string


class GetJobRequest(TypedDict, closed=True):
    job_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the job definition to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetJobRequest) -> dict:
    out: dict = {}
    out["JobName"] = value["job_name"]
    return out
