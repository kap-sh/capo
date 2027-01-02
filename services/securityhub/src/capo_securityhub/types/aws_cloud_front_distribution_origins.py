"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCloudFrontDistributionOrigins``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_cloud_front_distribution_origin_item_list


class AwsCloudFrontDistributionOrigins(TypedDict, closed=True):
    items: NotRequired[
        "capo_securityhub.types.aws_cloud_front_distribution_origin_item_list.AwsCloudFrontDistributionOriginItemList"
    ]
    """<p>A complex type that contains origins or origin groups for this distribution.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCloudFrontDistributionOrigins) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_securityhub.types.aws_cloud_front_distribution_origin_item_list

        out["Items"] = (
            capo_securityhub.types.aws_cloud_front_distribution_origin_item_list._serialize_json(
                value["items"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsCloudFrontDistributionOrigins:
    out: AwsCloudFrontDistributionOrigins = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_securityhub.types.aws_cloud_front_distribution_origin_item_list

        out["items"] = (
            capo_securityhub.types.aws_cloud_front_distribution_origin_item_list._deserialize_json(
                data["Items"]
            )
        )
    return out
