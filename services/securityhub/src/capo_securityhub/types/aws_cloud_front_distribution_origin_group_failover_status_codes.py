"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCloudFrontDistributionOriginGroupFailoverStatusCodes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_cloud_front_distribution_origin_group_failover_status_codes_item_list
    import capo_securityhub.types.integer


class AwsCloudFrontDistributionOriginGroupFailoverStatusCodes(TypedDict, closed=True):
    items: NotRequired[
        "capo_securityhub.types.aws_cloud_front_distribution_origin_group_failover_status_codes_item_list.AwsCloudFrontDistributionOriginGroupFailoverStatusCodesItemList"
    ]
    """<p>The list of status code values that can cause a failover to the next origin.</p>"""
    quantity: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of status codes that can cause a failover.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsCloudFrontDistributionOriginGroupFailoverStatusCodes,
) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_securityhub.types.aws_cloud_front_distribution_origin_group_failover_status_codes_item_list

        out["Items"] = (
            capo_securityhub.types.aws_cloud_front_distribution_origin_group_failover_status_codes_item_list._serialize_json(
                value["items"]
            )
        )
    if "quantity" in value:
        out["Quantity"] = value["quantity"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsCloudFrontDistributionOriginGroupFailoverStatusCodes:
    out: AwsCloudFrontDistributionOriginGroupFailoverStatusCodes = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_securityhub.types.aws_cloud_front_distribution_origin_group_failover_status_codes_item_list

        out["items"] = (
            capo_securityhub.types.aws_cloud_front_distribution_origin_group_failover_status_codes_item_list._deserialize_json(
                data["Items"]
            )
        )
    if data.get("Quantity") is not None:
        out["quantity"] = data["Quantity"]
    return out
