"""Generated from Smithy shape ``com.amazonaws.glue#UpdateJobRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.job_update
    import capo_glue.types.name_string


class UpdateJobRequest(TypedDict, closed=True):
    job_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the job definition to update.</p>"""
    job_update: "capo_glue.types.job_update.JobUpdate"
    """<p>Specifies the values with which to update the job definition. Unspecified configuration is removed or reset to default values.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateJobRequest) -> dict:
    out: dict = {}
    out["JobName"] = value["job_name"]
    import capo_glue.types.job_update

    out["JobUpdate"] = capo_glue.types.job_update._serialize_aws_json_1_1(
        value["job_update"]
    )
    return out


def _redact_sensitive(value: UpdateJobRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job_update" in value:
        import capo_glue.types.job_update

        out["job_update"] = capo_glue.types.job_update._redact_sensitive(
            value["job_update"]
        )
    return out
