"""Generated from Smithy shape ``com.amazonaws.glue#DQStopJobOnFailureOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.dq_stop_job_on_failure_timing


class DQStopJobOnFailureOptions(TypedDict, closed=True):
    stop_job_on_failure_timing: NotRequired[
        "capo_glue.types.dq_stop_job_on_failure_timing.DQStopJobOnFailureTiming"
    ]
    """<p>When to stop job if your data quality evaluation fails. Options are Immediate or AfterDataLoad.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DQStopJobOnFailureOptions) -> dict:
    out: dict = {}
    if "stop_job_on_failure_timing" in value:
        import capo_glue.types.dq_stop_job_on_failure_timing

        out["StopJobOnFailureTiming"] = (
            capo_glue.types.dq_stop_job_on_failure_timing._serialize_aws_json_1_1(
                value["stop_job_on_failure_timing"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> DQStopJobOnFailureOptions:
    out: DQStopJobOnFailureOptions = {}  # type: ignore[typeddict-item]
    if data.get("StopJobOnFailureTiming") is not None:
        import capo_glue.types.dq_stop_job_on_failure_timing

        out["stop_job_on_failure_timing"] = (
            capo_glue.types.dq_stop_job_on_failure_timing._deserialize_aws_json_1_1(
                data["StopJobOnFailureTiming"]
            )
        )
    return out
