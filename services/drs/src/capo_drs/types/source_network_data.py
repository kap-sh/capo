"""Generated from Smithy shape ``com.amazonaws.drs#SourceNetworkData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.large_bounded_string
    import capo_drs.types.source_network_id
    import capo_drs.types.vpc_id


class SourceNetworkData(TypedDict, closed=True):
    source_network_id: NotRequired["capo_drs.types.source_network_id.SourceNetworkID"]
    """<p>Source Network ID.</p>"""
    source_vpc: NotRequired["capo_drs.types.vpc_id.VpcID"]
    """<p>VPC ID protected by the Source Network.</p>"""
    target_vpc: NotRequired["capo_drs.types.vpc_id.VpcID"]
    """<p>ID of the recovered VPC following Source Network recovery.</p>"""
    stack_name: NotRequired["capo_drs.types.large_bounded_string.LargeBoundedString"]
    """<p>CloudFormation stack name that was deployed for recovering the Source Network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceNetworkData:
    out: SourceNetworkData = {}  # type: ignore[typeddict-item]
    if data.get("sourceNetworkID") is not None:
        out["source_network_id"] = data["sourceNetworkID"]
    if data.get("sourceVpc") is not None:
        out["source_vpc"] = data["sourceVpc"]
    if data.get("targetVpc") is not None:
        out["target_vpc"] = data["targetVpc"]
    if data.get("stackName") is not None:
        out["stack_name"] = data["stackName"]
    return out
