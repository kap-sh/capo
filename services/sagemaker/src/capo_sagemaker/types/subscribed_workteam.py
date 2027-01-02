"""Generated from Smithy shape ``com.amazonaws.sagemaker#SubscribedWorkteam``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.string
    import capo_sagemaker.types.string200
    import capo_sagemaker.types.workteam_arn


class SubscribedWorkteam(TypedDict, closed=True):
    workteam_arn: NotRequired["capo_sagemaker.types.workteam_arn.WorkteamArn"]
    """<p>The Amazon Resource Name (ARN) of the vendor that you have subscribed.</p>"""
    marketplace_title: NotRequired["capo_sagemaker.types.string200.String200"]
    """<p>The title of the service provided by the vendor in the Amazon Marketplace.</p>"""
    seller_name: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The name of the vendor in the Amazon Marketplace.</p>"""
    marketplace_description: NotRequired["capo_sagemaker.types.string200.String200"]
    """<p>The description of the vendor from the Amazon Marketplace.</p>"""
    listing_id: NotRequired["capo_sagemaker.types.string.String"]
    """<p>Marketplace product listing ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SubscribedWorkteam:
    out: SubscribedWorkteam = {}  # type: ignore[typeddict-item]
    if data.get("WorkteamArn") is not None:
        out["workteam_arn"] = data["WorkteamArn"]
    if data.get("MarketplaceTitle") is not None:
        out["marketplace_title"] = data["MarketplaceTitle"]
    if data.get("SellerName") is not None:
        out["seller_name"] = data["SellerName"]
    if data.get("MarketplaceDescription") is not None:
        out["marketplace_description"] = data["MarketplaceDescription"]
    if data.get("ListingId") is not None:
        out["listing_id"] = data["ListingId"]
    return out
