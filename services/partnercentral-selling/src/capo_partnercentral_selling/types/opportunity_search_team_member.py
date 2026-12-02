"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchTeamMember``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.job_title
    import capo_partnercentral_selling.types.search_team_member_name


class OpportunitySearchTeamMember(TypedDict, closed=True):
    first_name: NotRequired[
        "capo_partnercentral_selling.types.search_team_member_name.SearchTeamMemberName"
    ]
    """<p>The team member's first name.</p>"""
    last_name: NotRequired[
        "capo_partnercentral_selling.types.search_team_member_name.SearchTeamMemberName"
    ]
    """<p>The team member's last name.</p>"""
    business_title: NotRequired["capo_partnercentral_selling.types.job_title.JobTitle"]
    """<p>The team member's business title.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchTeamMember) -> dict:
    out: dict = {}
    if "first_name" in value:
        out["FirstName"] = value["first_name"]
    if "last_name" in value:
        out["LastName"] = value["last_name"]
    if "business_title" in value:
        out["BusinessTitle"] = value["business_title"]
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchTeamMember:
    out: OpportunitySearchTeamMember = {}  # type: ignore[typeddict-item]
    if data.get("FirstName") is not None:
        out["first_name"] = data["FirstName"]
    if data.get("LastName") is not None:
        out["last_name"] = data["LastName"]
    if data.get("BusinessTitle") is not None:
        out["business_title"] = data["BusinessTitle"]
    return out


def redact_sensitive(value: OpportunitySearchTeamMember) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "first_name" in value:
        out["first_name"] = "*** Sensitive Data Redacted ***"
    if "last_name" in value:
        out["last_name"] = "*** Sensitive Data Redacted ***"
    if "business_title" in value:
        out["business_title"] = "*** Sensitive Data Redacted ***"
    return out
