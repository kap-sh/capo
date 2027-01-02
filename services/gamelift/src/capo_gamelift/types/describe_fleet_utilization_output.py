"""Generated from Smithy shape ``com.amazonaws.gamelift#DescribeFleetUtilizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.fleet_utilization_list
    import capo_gamelift.types.non_zero_and_max_string


class DescribeFleetUtilizationOutput(TypedDict, closed=True):
    fleet_utilization: NotRequired[
        "capo_gamelift.types.fleet_utilization_list.FleetUtilizationList"
    ]
    """<p>A collection of objects containing utilization information for each requested fleet ID. Utilization objects are returned only for fleets that currently exist.</p>"""
    next_token: NotRequired[
        "capo_gamelift.types.non_zero_and_max_string.NonZeroAndMaxString"
    ]
    """<p>A token that indicates where to resume retrieving results on the next call to this operation. If no token is returned, these results represent the end of the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeFleetUtilizationOutput:
    out: DescribeFleetUtilizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("FleetUtilization") is not None:
        import capo_gamelift.types.fleet_utilization_list

        out["fleet_utilization"] = (
            capo_gamelift.types.fleet_utilization_list._deserialize_aws_json_1_1(
                data["FleetUtilization"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeFleetUtilizationOutput:
    out: DescribeFleetUtilizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("FleetUtilization") is not None:
        import capo_gamelift.types.fleet_utilization_list

        out["fleet_utilization"] = (
            capo_gamelift.types.fleet_utilization_list._deserialize_cbor(
                data["FleetUtilization"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
