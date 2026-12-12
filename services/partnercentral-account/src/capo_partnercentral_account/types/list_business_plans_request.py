"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlansRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_location
    import capo_partnercentral_account.types.business_plan_name
    import capo_partnercentral_account.types.business_plan_status
    import capo_partnercentral_account.types.catalog
    import capo_partnercentral_account.types.date_time
    import capo_partnercentral_account.types.max_results
    import capo_partnercentral_account.types.next_token


class ListBusinessPlansRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_account.types.catalog.Catalog"
    """<p>The catalog to list business plans in. Use one of the following values:</p> <ul> <li> <p> <code>AWS</code> - For production.</p> </li> <li> <p> <code>Sandbox</code> - For testing.</p> </li> </ul>"""
    max_results: NotRequired["capo_partnercentral_account.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in one page. The default is 25.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results, from a previous response.</p>"""
    status: NotRequired[
        "capo_partnercentral_account.types.business_plan_status.BusinessPlanStatus"
    ]
    """<p>Lists only plans with this status.</p>"""
    name: NotRequired[
        "capo_partnercentral_account.types.business_plan_name.BusinessPlanName"
    ]
    """<p>Lists only plans whose name contains this text. The match isn't case sensitive.</p>"""
    location: NotRequired[
        "capo_partnercentral_account.types.business_plan_location.BusinessPlanLocation"
    ]
    """<p>Lists only plans with exactly this location. A geographic region such as <code>NORTH_AMERICA</code> doesn't match plans whose location is a sub-region or country in that region.</p>"""
    ended_after: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>Lists only plans whose end date is on or after this date and time.</p>"""
    ended_before: NotRequired["capo_partnercentral_account.types.date_time.DateTime"]
    """<p>Lists only plans whose end date is before this date and time.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListBusinessPlansRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "status" in value:
        import capo_partnercentral_account.types.business_plan_status

        out["Status"] = (
            capo_partnercentral_account.types.business_plan_status.serialize_aws_json_1_0(
                value["status"]
            )
        )
    if "name" in value:
        out["Name"] = value["name"]
    if "location" in value:
        import capo_partnercentral_account.types.business_plan_location

        out["Location"] = (
            capo_partnercentral_account.types.business_plan_location.serialize_aws_json_1_0(
                value["location"]
            )
        )
    if "ended_after" in value:
        import capo_partnercentral_account.types.date_time

        out["EndedAfter"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["ended_after"]
            )
        )
    if "ended_before" in value:
        import capo_partnercentral_account.types.date_time

        out["EndedBefore"] = (
            capo_partnercentral_account.types.date_time.serialize_aws_json_1_0(
                value["ended_before"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> ListBusinessPlansRequest:
    out: ListBusinessPlansRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Status") is not None:
        import capo_partnercentral_account.types.business_plan_status

        out["status"] = (
            capo_partnercentral_account.types.business_plan_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Location") is not None:
        import capo_partnercentral_account.types.business_plan_location

        out["location"] = (
            capo_partnercentral_account.types.business_plan_location.deserialize_aws_json_1_0(
                data["Location"]
            )
        )
    if data.get("EndedAfter") is not None:
        import capo_partnercentral_account.types.date_time

        out["ended_after"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["EndedAfter"]
            )
        )
    if data.get("EndedBefore") is not None:
        import capo_partnercentral_account.types.date_time

        out["ended_before"] = (
            capo_partnercentral_account.types.date_time.deserialize_aws_json_1_0(
                data["EndedBefore"]
            )
        )
    return out
