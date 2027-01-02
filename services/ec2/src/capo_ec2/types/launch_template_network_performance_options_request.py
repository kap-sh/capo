"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateNetworkPerformanceOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.instance_bandwidth_weighting


class LaunchTemplateNetworkPerformanceOptionsRequest(TypedDict, closed=True):
    bandwidth_weighting: NotRequired[
        "capo_ec2.types.instance_bandwidth_weighting.InstanceBandwidthWeighting"
    ]
    """<p>Specify the bandwidth weighting option to boost the associated type of baseline bandwidth, as follows:</p> <dl> <dt>default</dt> <dd> <p>This option uses the standard bandwidth configuration for your instance type.</p> </dd> <dt>vpc-1</dt> <dd> <p>This option boosts your networking baseline bandwidth and reduces your EBS baseline bandwidth.</p> </dd> <dt>ebs-1</dt> <dd> <p>This option boosts your EBS baseline bandwidth and reduces your networking baseline bandwidth.</p> </dd> </dl>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateNetworkPerformanceOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "bandwidth_weighting" in value:
        import capo_ec2.types.instance_bandwidth_weighting

        capo_ec2.types.instance_bandwidth_weighting._serialize_ec2_query(
            value["bandwidth_weighting"], pairs, f"{key_prefix}BandwidthWeighting"
        )
