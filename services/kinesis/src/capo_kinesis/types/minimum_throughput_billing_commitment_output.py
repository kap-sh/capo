"""Generated from Smithy shape ``com.amazonaws.kinesis#MinimumThroughputBillingCommitmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis.types.minimum_throughput_billing_commitment_output_status
    import capo_kinesis.types.timestamp


class MinimumThroughputBillingCommitmentOutput(TypedDict, closed=True):
    status: "capo_kinesis.types.minimum_throughput_billing_commitment_output_status.MinimumThroughputBillingCommitmentOutputStatus"
    """<p>The current status of the minimum throughput billing commitment.</p>"""
    started_at: NotRequired["capo_kinesis.types.timestamp.Timestamp"]
    """<p>The timestamp when the commitment was started.</p>"""
    ended_at: NotRequired["capo_kinesis.types.timestamp.Timestamp"]
    """<p>The timestamp when the commitment was ended.</p>"""
    earliest_allowed_end_at: NotRequired["capo_kinesis.types.timestamp.Timestamp"]
    """<p>The earliest timestamp when the commitment can be ended.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MinimumThroughputBillingCommitmentOutput:
    out: MinimumThroughputBillingCommitmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_kinesis.types.minimum_throughput_billing_commitment_output_status

        out["status"] = (
            capo_kinesis.types.minimum_throughput_billing_commitment_output_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_kinesis.types.minimum_throughput_billing_commitment_output_status.MinimumThroughputBillingCommitmentOutputStatus",
            "",
        )
    if data.get("StartedAt") is not None:
        import capo_kinesis.types.timestamp

        out["started_at"] = capo_kinesis.types.timestamp._deserialize_aws_json_1_1(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_kinesis.types.timestamp

        out["ended_at"] = capo_kinesis.types.timestamp._deserialize_aws_json_1_1(
            data["EndedAt"]
        )
    if data.get("EarliestAllowedEndAt") is not None:
        import capo_kinesis.types.timestamp

        out["earliest_allowed_end_at"] = (
            capo_kinesis.types.timestamp._deserialize_aws_json_1_1(
                data["EarliestAllowedEndAt"]
            )
        )
    return out
