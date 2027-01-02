"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCloudFrontDistributionCacheBehaviors``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_cloud_front_distribution_cache_behaviors_item_list


class AwsCloudFrontDistributionCacheBehaviors(TypedDict, closed=True):
    items: NotRequired[
        "capo_securityhub.types.aws_cloud_front_distribution_cache_behaviors_item_list.AwsCloudFrontDistributionCacheBehaviorsItemList"
    ]
    """<p>The cache behaviors for the distribution.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCloudFrontDistributionCacheBehaviors) -> dict:
    out: dict = {}
    if "items" in value:
        import capo_securityhub.types.aws_cloud_front_distribution_cache_behaviors_item_list

        out["Items"] = (
            capo_securityhub.types.aws_cloud_front_distribution_cache_behaviors_item_list._serialize_json(
                value["items"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AwsCloudFrontDistributionCacheBehaviors:
    out: AwsCloudFrontDistributionCacheBehaviors = {}  # type: ignore[typeddict-item]
    if data.get("Items") is not None:
        import capo_securityhub.types.aws_cloud_front_distribution_cache_behaviors_item_list

        out["items"] = (
            capo_securityhub.types.aws_cloud_front_distribution_cache_behaviors_item_list._deserialize_json(
                data["Items"]
            )
        )
    return out
