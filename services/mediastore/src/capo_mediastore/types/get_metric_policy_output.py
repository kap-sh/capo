"""Generated from Smithy shape ``com.amazonaws.mediastore#GetMetricPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediastore.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediastore.types.metric_policy


class GetMetricPolicyOutput(TypedDict, closed=True):
    metric_policy: "capo_mediastore.types.metric_policy.MetricPolicy"
    """<p>The metric policy that is associated with the specific container.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetMetricPolicyOutput:
    out: GetMetricPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("MetricPolicy") is not None:
        import capo_mediastore.types.metric_policy

        out["metric_policy"] = (
            capo_mediastore.types.metric_policy._deserialize_aws_json_1_1(
                data["MetricPolicy"]
            )
        )
    else:
        raise DeserializationError("GetMetricPolicyOutput.metric_policy required")
    return out
