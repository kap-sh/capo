"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#PutBusinessPlanSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.aws_engagement
    import capo_partnercentral_account.types.date_time


class PutBusinessPlanSettingsResponse(TypedDict, closed=True):
    allow_aws_engagement: (
        "capo_partnercentral_account.types.aws_engagement.AwsEngagement"
    )
    """<p>Indicates whether you allow AWS to make changes to your business plans in the catalog.</p>"""
    updated_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The date and time when the setting last changed, in ISO 8601 format (UTC). If the request didn't change the setting, this is the time of the earlier change. The response doesn't include this field if the setting has never been set in the catalog.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PutBusinessPlanSettingsResponse) -> dict:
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


def deserialize_aws_json_1_0(data: dict) -> PutBusinessPlanSettingsResponse:
    out: PutBusinessPlanSettingsResponse = {}  # type: ignore[typeddict-item]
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
