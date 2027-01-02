"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeIpRestrictionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.ip_restriction_rule_map
    import capo_quicksight.types.nullable_boolean
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.vpc_endpoint_id_restriction_rule_map
    import capo_quicksight.types.vpc_id_restriction_rule_map


class DescribeIpRestrictionResponse(TypedDict, closed=True):
    aws_account_id: NotRequired["capo_quicksight.types.aws_account_id.AwsAccountId"]
    """<p>The ID of the Amazon Web Services account that contains the IP rules.</p>"""
    ip_restriction_rule_map: NotRequired[
        "capo_quicksight.types.ip_restriction_rule_map.IpRestrictionRuleMap"
    ]
    """<p>A map that describes the IP rules with CIDR range and description.</p>"""
    vpc_id_restriction_rule_map: NotRequired[
        "capo_quicksight.types.vpc_id_restriction_rule_map.VpcIdRestrictionRuleMap"
    ]
    """<p>A map of allowed VPC IDs and their rule descriptions.</p>"""
    vpc_endpoint_id_restriction_rule_map: NotRequired[
        "capo_quicksight.types.vpc_endpoint_id_restriction_rule_map.VpcEndpointIdRestrictionRuleMap"
    ]
    """<p>A map of allowed VPC endpoint IDs and their rule descriptions.</p>"""
    enabled: NotRequired["capo_quicksight.types.nullable_boolean.NullableBoolean"]
    """<p>A value that specifies whether IP rules are turned on.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeIpRestrictionResponse:
    out: DescribeIpRestrictionResponse = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    if data.get("IpRestrictionRuleMap") is not None:
        import capo_quicksight.types.ip_restriction_rule_map

        out["ip_restriction_rule_map"] = (
            capo_quicksight.types.ip_restriction_rule_map._deserialize_json(
                data["IpRestrictionRuleMap"]
            )
        )
    if data.get("VpcIdRestrictionRuleMap") is not None:
        import capo_quicksight.types.vpc_id_restriction_rule_map

        out["vpc_id_restriction_rule_map"] = (
            capo_quicksight.types.vpc_id_restriction_rule_map._deserialize_json(
                data["VpcIdRestrictionRuleMap"]
            )
        )
    if data.get("VpcEndpointIdRestrictionRuleMap") is not None:
        import capo_quicksight.types.vpc_endpoint_id_restriction_rule_map

        out["vpc_endpoint_id_restriction_rule_map"] = (
            capo_quicksight.types.vpc_endpoint_id_restriction_rule_map._deserialize_json(
                data["VpcEndpointIdRestrictionRuleMap"]
            )
        )
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
