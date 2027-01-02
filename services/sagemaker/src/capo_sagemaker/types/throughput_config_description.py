"""Generated from Smithy shape ``com.amazonaws.sagemaker#ThroughputConfigDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_unit
    import capo_sagemaker.types.throughput_mode


class ThroughputConfigDescription(TypedDict, closed=True):
    throughput_mode: NotRequired["capo_sagemaker.types.throughput_mode.ThroughputMode"]
    """<p>The mode used for your feature group throughput: <code>ON_DEMAND</code> or <code>PROVISIONED</code>. </p>"""
    provisioned_read_capacity_units: NotRequired[
        "capo_sagemaker.types.capacity_unit.CapacityUnit"
    ]
    """<p> For provisioned feature groups with online store enabled, this indicates the read throughput you are billed for and can consume without throttling. </p> <p>This field is not applicable for on-demand feature groups. </p>"""
    provisioned_write_capacity_units: NotRequired[
        "capo_sagemaker.types.capacity_unit.CapacityUnit"
    ]
    """<p> For provisioned feature groups, this indicates the write throughput you are billed for and can consume without throttling. </p> <p>This field is not applicable for on-demand feature groups. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ThroughputConfigDescription:
    out: ThroughputConfigDescription = {}  # type: ignore[typeddict-item]
    if data.get("ThroughputMode") is not None:
        import capo_sagemaker.types.throughput_mode

        out["throughput_mode"] = (
            capo_sagemaker.types.throughput_mode._deserialize_aws_json_1_1(
                data["ThroughputMode"]
            )
        )
    if data.get("ProvisionedReadCapacityUnits") is not None:
        out["provisioned_read_capacity_units"] = data["ProvisionedReadCapacityUnits"]
    if data.get("ProvisionedWriteCapacityUnits") is not None:
        out["provisioned_write_capacity_units"] = data["ProvisionedWriteCapacityUnits"]
    return out
