"""Generated from Smithy shape ``com.amazonaws.configservice#AggregationAuthorization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.account_id
    import capo_config_service.types.aws_region
    import capo_config_service.types.date
    import capo_config_service.types.string


class AggregationAuthorization(TypedDict, closed=True):
    aggregation_authorization_arn: NotRequired[
        "capo_config_service.types.string.String"
    ]
    """<p>The Amazon Resource Name (ARN) of the aggregation object.</p>"""
    authorized_account_id: NotRequired["capo_config_service.types.account_id.AccountId"]
    """<p>The 12-digit account ID of the account authorized to aggregate data.</p>"""
    authorized_aws_region: NotRequired["capo_config_service.types.aws_region.AwsRegion"]
    """<p>The region authorized to collect aggregated data.</p>"""
    creation_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time stamp when the aggregation authorization was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregationAuthorization:
    out: AggregationAuthorization = {}  # type: ignore[typeddict-item]
    if data.get("AggregationAuthorizationArn") is not None:
        out["aggregation_authorization_arn"] = data["AggregationAuthorizationArn"]
    if data.get("AuthorizedAccountId") is not None:
        out["authorized_account_id"] = data["AuthorizedAccountId"]
    if data.get("AuthorizedAwsRegion") is not None:
        out["authorized_aws_region"] = data["AuthorizedAwsRegion"]
    if data.get("CreationTime") is not None:
        import capo_config_service.types.date

        out["creation_time"] = capo_config_service.types.date._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
