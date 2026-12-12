"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CancelBusinessPlanResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.analysis_document
    import capo_partnercentral_account.types.business_plan_arn
    import capo_partnercentral_account.types.business_plan_id
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.business_plan_name
    import capo_partnercentral_account.types.business_plan_status
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time


class CancelBusinessPlanResponse(TypedDict, closed=True):
    id: "capo_partnercentral_account.types.business_plan_id.BusinessPlanId"
    """<p>The ID of the business plan.</p>"""
    arn: "capo_partnercentral_account.types.business_plan_arn.BusinessPlanArn"
    """<p>The Amazon Resource Name (ARN) of the business plan.</p>"""
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan: <code>AWS</code> for production or <code>Sandbox</code> for testing.</p>"""
    name: "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
    """<p>The name of the business plan.</p>"""
    ended_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The end date of the business plan. Its UTC calendar year is the plan year.</p>"""
    location: (
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    )
    """<p>The location that the business plan covers. Locations have four levels: <code>GLOBAL</code>, a geographic region such as <code>NORTH_AMERICA</code>, a sub-region such as <code>CANADA_SUB_REGION</code>, and a country, as an ISO 3166-1 alpha-2 code such as <code>CA</code>. Each level contains the levels below it.</p>"""
    analysis_document: (
        "capo_partnercentral_account.types.analysis_document.AnalysisDocument"
    )
    """<p>The narrative of the business plan, as Markdown text.</p>"""
    status: "capo_partnercentral_account.types.business_plan_status.BusinessPlanStatus"
    """<p>The status of the business plan. A plan has one of the following statuses:</p> <ul> <li> <p> <code>DRAFT</code> - A new plan, or a plan that AWS asked you to change.</p> </li> <li> <p> <code>IN_REVIEW</code> - You submitted the plan, and AWS is reviewing it.</p> </li> <li> <p> <code>ACTIVE</code> - AWS approved the plan.</p> </li> <li> <p> <code>CANCELED</code> - You or AWS canceled the plan. This status is final.</p> </li> <li> <p> <code>COMPLETED</code> - The plan's end date passed while the plan was <code>ACTIVE</code>. This status is final.</p> </li> </ul>"""
    created_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the business plan was created, in ISO 8601 format (UTC).</p>"""
    updated_at: "capo_partnercentral_account.types.date_time.DateTime"
    """<p>The date and time when the business plan was last updated, in ISO 8601 format (UTC).</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CancelBusinessPlanResponse) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Arn"] = value["arn"]
    out["Catalog"] = value["catalog"]
    out["Name"] = value["name"]
    import capo_partnercentral_account.types.date_time

    out["EndedAt"] = capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
        value["ended_at"]
    )
    import capo_partnercentral_account.types.business_plan_location

    out["Location"] = (
        capo_partnercentral_account.types.business_plan_location.serialize_aws_json_1_0(
            value["location"]
        )
    )
    out["AnalysisDocument"] = value["analysis_document"]
    import capo_partnercentral_account.types.business_plan_status

    out["Status"] = (
        capo_partnercentral_account.types.business_plan_status.serialize_aws_json_1_0(
            value["status"]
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


def deserialize_aws_json_1_0(data: dict) -> CancelBusinessPlanResponse:
    out: CancelBusinessPlanResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("EndedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["ended_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["EndedAt"]
            )
        )
    else:
        import datetime

        out["ended_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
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
    if data.get("AnalysisDocument") is not None:
        out["analysis_document"] = data["AnalysisDocument"]
    else:
        out["analysis_document"] = ""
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


def redact_sensitive(value: CancelBusinessPlanResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "analysis_document" in value:
        out["analysis_document"] = "*** Sensitive Data Redacted ***"
    return out
