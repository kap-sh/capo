"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSpotFleetRequestsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.spot_fleet_request_config_set
    import capo_ec2.types.string


class DescribeSpotFleetRequestsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    spot_fleet_request_configs: NotRequired[
        "capo_ec2.types.spot_fleet_request_config_set.SpotFleetRequestConfigSet"
    ]
    """<p>Information about the configuration of your Spot Fleet.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeSpotFleetRequestsResponse:
    out: DescribeSpotFleetRequestsResponse = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_spot_fleet_request_configs = el.find("spotFleetRequestConfigSet")
    if child_spot_fleet_request_configs is not None:
        import capo_ec2.types.spot_fleet_request_config_set

        out["spot_fleet_request_configs"] = (
            capo_ec2.types.spot_fleet_request_config_set._deserialize_ec2_query(
                child_spot_fleet_request_configs
            )
        )
    return out


def _redact_sensitive(value: DescribeSpotFleetRequestsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "spot_fleet_request_configs" in value:
        import capo_ec2.types.spot_fleet_request_config_set

        out["spot_fleet_request_configs"] = (
            capo_ec2.types.spot_fleet_request_config_set._redact_sensitive(
                value["spot_fleet_request_configs"]
            )
        )
    return out
