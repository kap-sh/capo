"""Generated from Smithy shape ``com.amazonaws.iot#AwsJobExecutionsRolloutConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_job_exponential_rollout_rate
    import capo_iot.types.maximum_per_minute


class AwsJobExecutionsRolloutConfig(TypedDict, closed=True):
    maximum_per_minute: NotRequired[
        "capo_iot.types.maximum_per_minute.MaximumPerMinute"
    ]
    """<p>The maximum number of OTA update job executions started per minute.</p>"""
    exponential_rate: NotRequired[
        "capo_iot.types.aws_job_exponential_rollout_rate.AwsJobExponentialRolloutRate"
    ]
    """<p>The rate of increase for a job rollout. This parameter allows you to define an exponential rate increase for a job rollout.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsJobExecutionsRolloutConfig) -> dict:
    out: dict = {}
    if "maximum_per_minute" in value:
        out["maximumPerMinute"] = value["maximum_per_minute"]
    if "exponential_rate" in value:
        import capo_iot.types.aws_job_exponential_rollout_rate

        out["exponentialRate"] = (
            capo_iot.types.aws_job_exponential_rollout_rate._serialize_json(
                value["exponential_rate"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsJobExecutionsRolloutConfig:
    out: AwsJobExecutionsRolloutConfig = {}  # type: ignore[typeddict-item]
    if data.get("maximumPerMinute") is not None:
        out["maximum_per_minute"] = data["maximumPerMinute"]
    if data.get("exponentialRate") is not None:
        import capo_iot.types.aws_job_exponential_rollout_rate

        out["exponential_rate"] = (
            capo_iot.types.aws_job_exponential_rollout_rate._deserialize_json(
                data["exponentialRate"]
            )
        )
    return out
