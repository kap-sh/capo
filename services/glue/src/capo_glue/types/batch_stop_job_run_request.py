"""Generated from Smithy shape ``com.amazonaws.glue#BatchStopJobRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.batch_stop_job_run_job_run_id_list
    import capo_glue.types.name_string


class BatchStopJobRunRequest(TypedDict, closed=True):
    job_name: "capo_glue.types.name_string.NameString"
    """<p>The name of the job definition for which to stop job runs.</p>"""
    job_run_ids: (
        "capo_glue.types.batch_stop_job_run_job_run_id_list.BatchStopJobRunJobRunIdList"
    )
    """<p>A list of the <code>JobRunIds</code> that should be stopped for that job definition.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchStopJobRunRequest) -> dict:
    out: dict = {}
    out["JobName"] = value["job_name"]
    import capo_glue.types.batch_stop_job_run_job_run_id_list

    out["JobRunIds"] = (
        capo_glue.types.batch_stop_job_run_job_run_id_list._serialize_aws_json_1_1(
            value["job_run_ids"]
        )
    )
    return out
