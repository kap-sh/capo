"""Generated from Smithy shape ``com.amazonaws.sagemaker#ThroughputConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_unit
    import capo_sagemaker.types.throughput_mode


class ThroughputConfig(TypedDict, closed=True):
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
def _serialize_aws_json_1_1(value: ThroughputConfig) -> dict:
    out: dict = {}
    if "throughput_mode" in value:
        import capo_sagemaker.types.throughput_mode

        out["ThroughputMode"] = (
            capo_sagemaker.types.throughput_mode._serialize_aws_json_1_1(
                value["throughput_mode"]
            )
        )
    if "provisioned_read_capacity_units" in value:
        out["ProvisionedReadCapacityUnits"] = value["provisioned_read_capacity_units"]
    if "provisioned_write_capacity_units" in value:
        out["ProvisionedWriteCapacityUnits"] = value["provisioned_write_capacity_units"]
    return out
