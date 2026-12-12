"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#CreateBusinessPlanRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.analysis_document
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.business_plan_name
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.client_token
    import capo_partnercentral_account.types.date_time
    import capo_partnercentral_account.types.tag_list


class CreateBusinessPlanRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog to create the business plan in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    client_token: NotRequired[
        "capo_partnercentral_account.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a request with the same token and the same parameters, the operation doesn't make the change again and returns the result of the first request. If you use the same token with different parameters, the operation returns a <code>ConflictException</code>. If you use an AWS SDK and don't provide a token, the SDK generates one.</p>"""
    name: "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
    """<p>The name of the business plan. It must be unique among your business plans in the catalog, including canceled and completed plans.</p>"""
    ended_at: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>The end date of the business plan. You must provide this value. Its UTC calendar year is the plan year, which must be the current year or the next year.</p>"""
    location: (
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    )
    """<p>The location that the business plan covers. Locations have four levels: <code>GLOBAL</code>, a geographic region such as <code>NORTH_AMERICA</code>, a sub-region such as <code>CANADA_SUB_REGION</code>, and a country, as an ISO 3166-1 alpha-2 code such as <code>CA</code>. Each level contains the levels below it.</p>"""
    analysis_document: NotRequired[
        "capo_partnercentral_account.types.analysis_document.AnalysisDocument"
    ]
    """<p>The narrative of the business plan, as Markdown text. If you don't provide it, the plan starts with a narrative template.</p>"""
    tags: NotRequired["capo_partnercentral_account.types.tag_list.TagList"]
    """<p>The tags to add to the business plan. Business plan responses don't include tags. To get a plan's tags, call <code>ListTagsForResource</code>.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CreateBusinessPlanRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    if "ended_at" in value:
        import capo_partnercentral_account.types.date_time

        out["EndedAt"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["ended_at"]
            )
        )
    import capo_partnercentral_account.types.business_plan_location

    out["Location"] = (
        capo_partnercentral_account.types.business_plan_location.serialize_aws_json_1_0(
            value["location"]
        )
    )
    if "analysis_document" in value:
        out["AnalysisDocument"] = value["analysis_document"]
    if "tags" in value:
        import capo_partnercentral_account.types.tag_list

        out["Tags"] = capo_partnercentral_account.types.tag_list.serialize_aws_json_1_0(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> CreateBusinessPlanRequest:
    out: CreateBusinessPlanRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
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
    if data.get("Tags") is not None:
        import capo_partnercentral_account.types.tag_list

        out["tags"] = (
            capo_partnercentral_account.types.tag_list.deserialize_aws_json_1_0(
                data["Tags"]
            )
        )
    return out


def redact_sensitive(value: CreateBusinessPlanRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "analysis_document" in value:
        out["analysis_document"] = "*** Sensitive Data Redacted ***"
    return out
