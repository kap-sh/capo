"""Generated from Smithy shape ``com.amazonaws.kinesis#UpdateAccountSettingsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.minimum_throughput_billing_commitment_input


class UpdateAccountSettingsInput(TypedDict, closed=True):
    minimum_throughput_billing_commitment: "capo_kinesis.types.minimum_throughput_billing_commitment_input.MinimumThroughputBillingCommitmentInput"
    """<p>Specifies the minimum throughput billing commitment configuration for your account.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateAccountSettingsInput) -> dict:
    out: dict = {}
    import capo_kinesis.types.minimum_throughput_billing_commitment_input

    out["MinimumThroughputBillingCommitment"] = (
        capo_kinesis.types.minimum_throughput_billing_commitment_input._serialize_aws_json_1_1(
            value["minimum_throughput_billing_commitment"]
        )
    )
    return out
