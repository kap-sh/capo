"""Generated from Smithy shape ``com.amazonaws.configservice#PutAggregationAuthorizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.account_id
    import capo_config_service.types.aws_region
    import capo_config_service.types.tags_list


class PutAggregationAuthorizationRequest(TypedDict, closed=True):
    authorized_account_id: "capo_config_service.types.account_id.AccountId"
    """<p>The 12-digit account ID of the account authorized to aggregate data.</p>"""
    authorized_aws_region: "capo_config_service.types.aws_region.AwsRegion"
    """<p>The region authorized to collect aggregated data.</p>"""
    tags: NotRequired["capo_config_service.types.tags_list.TagsList"]
    """<p>An array of tag object.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutAggregationAuthorizationRequest) -> dict:
    out: dict = {}
    out["AuthorizedAccountId"] = value["authorized_account_id"]
    out["AuthorizedAwsRegion"] = value["authorized_aws_region"]
    if "tags" in value:
        import capo_config_service.types.tags_list

        out["Tags"] = capo_config_service.types.tags_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
