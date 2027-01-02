"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#PutDeliveryDestinationPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.policy


class PutDeliveryDestinationPolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_cloudwatch_logs.types.policy.Policy"]
    """<p>The contents of the policy that you just created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutDeliveryDestinationPolicyResponse:
    out: PutDeliveryDestinationPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("policy") is not None:
        import capo_cloudwatch_logs.types.policy

        out["policy"] = capo_cloudwatch_logs.types.policy._deserialize_aws_json_1_1(
            data["policy"]
        )
    return out
