"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchAccount``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.industry
    import capo_partnercentral_selling.types.opportunity_search_address
    import capo_partnercentral_selling.types.search_aws_account
    import capo_partnercentral_selling.types.search_company_name


class OpportunitySearchAccount(TypedDict, closed=True):
    company_name: NotRequired[
        "capo_partnercentral_selling.types.search_company_name.SearchCompanyName"
    ]
    """<p>The name of the end customer company on the opportunity.</p>"""
    industry: NotRequired["capo_partnercentral_selling.types.industry.Industry"]
    """<p>The industry of the end customer on the opportunity.</p>"""
    aws_account_id: NotRequired[
        "capo_partnercentral_selling.types.search_aws_account.SearchAwsAccount"
    ]
    """<p>The end customer company's AWS account ID, if known or available.</p>"""
    address: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_address.OpportunitySearchAddress"
    ]
    """<p>The end customer address details for the opportunity.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchAccount) -> dict:
    out: dict = {}
    if "company_name" in value:
        out["CompanyName"] = value["company_name"]
    if "industry" in value:
        import capo_partnercentral_selling.types.industry

        out["Industry"] = (
            capo_partnercentral_selling.types.industry.serialize_aws_json_1_0(
                value["industry"]
            )
        )
    if "aws_account_id" in value:
        out["AwsAccountId"] = value["aws_account_id"]
    if "address" in value:
        import capo_partnercentral_selling.types.opportunity_search_address

        out["Address"] = (
            capo_partnercentral_selling.types.opportunity_search_address.serialize_aws_json_1_0(
                value["address"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchAccount:
    out: OpportunitySearchAccount = {}  # type: ignore[typeddict-item]
    if data.get("CompanyName") is not None:
        out["company_name"] = data["CompanyName"]
    if data.get("Industry") is not None:
        import capo_partnercentral_selling.types.industry

        out["industry"] = (
            capo_partnercentral_selling.types.industry.deserialize_aws_json_1_0(
                data["Industry"]
            )
        )
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    if data.get("Address") is not None:
        import capo_partnercentral_selling.types.opportunity_search_address

        out["address"] = (
            capo_partnercentral_selling.types.opportunity_search_address.deserialize_aws_json_1_0(
                data["Address"]
            )
        )
    return out


def redact_sensitive(value: OpportunitySearchAccount) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "company_name" in value:
        out["company_name"] = "*** Sensitive Data Redacted ***"
    if "aws_account_id" in value:
        out["aws_account_id"] = "*** Sensitive Data Redacted ***"
    if "address" in value:
        import capo_partnercentral_selling.types.opportunity_search_address

        out["address"] = (
            capo_partnercentral_selling.types.opportunity_search_address.redact_sensitive(
                value["address"]
            )
        )
    return out
