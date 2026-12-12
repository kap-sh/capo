"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#UpdateBusinessPlanRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.analysis_document
    import capo_partnercentral_account.types.business_plan_identifier
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.business_plan_name
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time


class UpdateBusinessPlanRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog of the business plan. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    identifier: "capo_partnercentral_account.types.business_plan_identifier.BusinessPlanIdentifier"
    """<p>The business plan. Specify one of the following:</p> <ul> <li> <p>The plan ID, for example <code>bp-a1b2c3d4e5f6g</code>.</p> </li> <li> <p>The plan's Amazon Resource Name (ARN). Its catalog must match <code>Catalog</code>.</p> </li> </ul>"""
    name: NotRequired[
        "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
    ]
    """<p>The new name of the business plan. It must be unique among your business plans in the catalog.</p>"""
    ended_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The new end date of the business plan. It must be in the same UTC calendar year as the current end date.</p>"""
    location: NotRequired[
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    ]
    """<p>The new location of the business plan. It must be the same as, or contain, the location of every item in the plan. For example, if an item's location is <code>CANADA_SUB_REGION</code>, the plan's location must be <code>CANADA_SUB_REGION</code>, <code>NORTH_AMERICA</code>, or <code>GLOBAL</code>.</p>"""
    analysis_document: NotRequired[
        "capo_partnercentral_account.types.analysis_document.AnalysisDocument"
    ]
    """<p>The new narrative of the business plan, as Markdown text. It replaces the current narrative.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UpdateBusinessPlanRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    out["Identifier"] = value["identifier"]
    if "name" in value:
        out["Name"] = value["name"]
    if "ended_at" in value:
        import capo_partnercentral_account.types.date_time

        out["EndedAt"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["ended_at"]
            )
        )
    if "location" in value:
        import capo_partnercentral_account.types.business_plan_location

        out["Location"] = (
            capo_partnercentral_account.types.business_plan_location.serialize_aws_json_1_0(
                value["location"]
            )
        )
    if "analysis_document" in value:
        out["AnalysisDocument"] = value["analysis_document"]
    return out


def deserialize_aws_json_1_0(data: dict) -> UpdateBusinessPlanRequest:
    out: UpdateBusinessPlanRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("EndedAt") is not None:
        import capo_partnercentral_account.types.date_time

        out["ended_at"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["EndedAt"]
            )
        )
    if data.get("Location") is not None:
        import capo_partnercentral_account.types.business_plan_location

        out["location"] = (
            capo_partnercentral_account.types.business_plan_location.deserialize_aws_json_1_0(
                data["Location"]
            )
        )
    if data.get("AnalysisDocument") is not None:
        out["analysis_document"] = data["AnalysisDocument"]
    return out


def redact_sensitive(value: UpdateBusinessPlanRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "analysis_document" in value:
        out["analysis_document"] = "*** Sensitive Data Redacted ***"
    return out
