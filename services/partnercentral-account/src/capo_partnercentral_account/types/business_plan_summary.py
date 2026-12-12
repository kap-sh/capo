"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#BusinessPlanSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.business_plan_name
    import capo_partnercentral_account.types.business_plan_status
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time


class BusinessPlanSummary(TypedDict, closed=True):
    id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan.</p>"""
    arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    name: "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
    """<p>The name of the business plan.</p>"""
    status: "capo_partnercentral_account.types.business_plan_status.BusinessPlanStatus"
    """<p>The status of the business plan.</p>"""
    location: (
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    )
    """<p>The location that the business plan covers.</p>"""
    ended_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The end date of the business plan. Its UTC calendar year is the plan year.</p>"""
    created_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the business plan was created, in ISO 8601 format (UTC).</p>"""
    updated_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the business plan was last updated, in ISO 8601 format (UTC).</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessPlanSummary) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    out["Catalog"] = value["catalog"]
    out["Name"] = value["name"]
    import capo_partnercentral_account.types.business_plan_status

    out["Status"] = (
        capo_partnercentral_account.types.business_plan_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    import capo_partnercentral_account.types.business_plan_location

    out["Location"] = (
        capo_partnercentral_account.types.business_plan_location.serialize_aws_json_1_0(
            value["location"]
        )
    )
    if "ended_at" in value:
        import capo_partnercentral_account.types.date_time

        out["EndedAt"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["ended_at"]
            )
        )
    import capo_partnercentral_account.types.date_time

    out["CreatedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["created_at"]
        )
    )
    import capo_partnercentral_account.types.date_time

    out["UpdatedAt"] = (
        capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
            value["updated_at"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> BusinessPlanSummary:
    out: BusinessPlanSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_account.types.business_plan_status

        out["status"] = (
            capo_partnercentral_account.types.business_plan_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_status.BusinessPlanStatus",
            "",
        )
    if data.get("Location") is not None:
        import capo_partnercentral_account.types.business_plan_location

        out["location"] = (
            capo_partnercentral_account.types.business_plan_location.deserialize_aws_json_1_0(
                data["Location"]
            )
        )
    else:
        import typing

        out["location"] = typing.cast(
            "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation",
            "",
        )
    if data.get("EndedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["ended_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["EndedAt"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["created_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["updated_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["UpdatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
