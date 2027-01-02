"""Generated from Smithy shape ``com.amazonaws.kinesis#UpdateAccountSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.minimum_throughput_billing_commitment_output


class UpdateAccountSettingsOutput(TypedDict, closed=True):
    minimum_throughput_billing_commitment: NotRequired[
        "capo_kinesis.types.minimum_throughput_billing_commitment_output.MinimumThroughputBillingCommitmentOutput"
    ]
    """<p>The updated configuration of the minimum throughput billing commitment for your account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateAccountSettingsOutput:
    out: UpdateAccountSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("MinimumThroughputBillingCommitment") is not None:
        import capo_kinesis.types.minimum_throughput_billing_commitment_output

        out["minimum_throughput_billing_commitment"] = (
            capo_kinesis.types.minimum_throughput_billing_commitment_output._deserialize_aws_json_1_1(
                data["MinimumThroughputBillingCommitment"]
            )
        )
    return out
