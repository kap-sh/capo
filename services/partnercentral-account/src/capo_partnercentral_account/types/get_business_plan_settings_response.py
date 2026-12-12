"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#GetBusinessPlanSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.aws_engagement
    import capo_partnercentral_account.types.date_time


class GetBusinessPlanSettingsResponse(TypedDict, closed=True):
    allow_aws_engagement: (
        "capo_partnercentral_account.types.aws_engagement.AwsEngagement"
    )
    """<p>Indicates whether you allow AWS to make changes to your business plans in the catalog. The value is <code>DISABLED</code> if you have never turned on AWS engagement in the catalog.</p>"""
    updated_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The date and time when the setting last changed, in ISO 8601 format (UTC). The response doesn't include this field if you have never turned on AWS engagement in the catalog.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetBusinessPlanSettingsResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_account.types.aws_engagement

    out["AllowAwsEngagement"] = (
        capo_partnercentral_account.types.aws_engagement.serialize_aws_json_1_0(
            value["allow_aws_engagement"]
        )
    )
    if "updated_at" in value:
        import capo_partnercentral_account.types.date_time

        out["UpdatedAt"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["updated_at"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetBusinessPlanSettingsResponse:
    out: GetBusinessPlanSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AllowAwsEngagement") is not None:
        import capo_partnercentral_account.types.aws_engagement

        out["allow_aws_engagement"] = (
            capo_partnercentral_account.types.aws_engagement.deserialize_aws_json_1_0(
                data["AllowAwsEngagement"]
            )
        )
    else:
        import typing

        out["allow_aws_engagement"] = typing.cast(
            "capo_partnercentral_account.types.aws_engagement.AwsEngagement", ""
        )
    if data.get("UpdatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["updated_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["UpdatedAt"]
            )
        )
    return out
