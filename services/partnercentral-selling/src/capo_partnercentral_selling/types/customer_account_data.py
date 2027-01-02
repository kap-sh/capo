"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountData``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.address
    import capo_partnercentral_selling.types.domain
    import capo_partnercentral_selling.types.duns_number
    import capo_partnercentral_selling.types.name
    import capo_partnercentral_selling.types.website_url


class CustomerAccountData(TypedDict, closed=True):
    company_name: "capo_partnercentral_selling.types.name.Name"
    """<p>The name of the customer company.</p>"""
    website_url: NotRequired["capo_partnercentral_selling.types.website_url.WebsiteUrl"]
    """<p>The website URL of the customer company.</p>"""
    duns: NotRequired["capo_partnercentral_selling.types.duns_number.DunsNumber"]
    """<p>The Data Universal Numbering System (DUNS) number of the customer company.</p>"""
    address: NotRequired["capo_partnercentral_selling.types.address.Address"]
    """<p>The address of the customer company.</p>"""
    industry: NotRequired["str"]
    """<p>The industry of the customer company.</p>"""
    other_industry: NotRequired["str"]
    """<p>A description of the industry, used when the industry is <code>Other</code>.</p>"""
    domain: NotRequired["capo_partnercentral_selling.types.domain.Domain"]
    """<p>The internet domain of the customer company, such as <code>example.com</code>.</p>"""
    parent_company_name: NotRequired["capo_partnercentral_selling.types.name.Name"]
    """<p>The name of the parent company of the customer company, if any.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CustomerAccountData) -> dict:
    out: dict = {}
    out["CompanyName"] = value["company_name"]
    if "website_url" in value:
        out["WebsiteUrl"] = value["website_url"]
    if "duns" in value:
        out["Duns"] = value["duns"]
    if "address" in value:
        import capo_partnercentral_selling.types.address

        out["Address"] = (
            capo_partnercentral_selling.types.address._serialize_aws_json_1_0(
                value["address"]
            )
        )
    if "industry" in value:
        out["Industry"] = value["industry"]
    if "other_industry" in value:
        out["OtherIndustry"] = value["other_industry"]
    if "domain" in value:
        out["Domain"] = value["domain"]
    if "parent_company_name" in value:
        out["ParentCompanyName"] = value["parent_company_name"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> CustomerAccountData:
    out: CustomerAccountData = {}  # type: ignore[typeddict-item]
    if data.get("CompanyName") is not None:
        out["company_name"] = data["CompanyName"]
    else:
        out["company_name"] = ""
    if data.get("WebsiteUrl") is not None:
        out["website_url"] = data["WebsiteUrl"]
    if data.get("Duns") is not None:
        out["duns"] = data["Duns"]
    if data.get("Address") is not None:
        import capo_partnercentral_selling.types.address

        out["address"] = (
            capo_partnercentral_selling.types.address._deserialize_aws_json_1_0(
                data["Address"]
            )
        )
    if data.get("Industry") is not None:
        out["industry"] = data["Industry"]
    if data.get("OtherIndustry") is not None:
        out["other_industry"] = data["OtherIndustry"]
    if data.get("Domain") is not None:
        out["domain"] = data["Domain"]
    if data.get("ParentCompanyName") is not None:
        out["parent_company_name"] = data["ParentCompanyName"]
    return out


def _redact_sensitive(value: CustomerAccountData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "company_name" in value:
        out["company_name"] = "*** Sensitive Data Redacted ***"
    if "website_url" in value:
        out["website_url"] = "*** Sensitive Data Redacted ***"
    if "duns" in value:
        out["duns"] = "*** Sensitive Data Redacted ***"
    if "address" in value:
        import capo_partnercentral_selling.types.address

        out["address"] = capo_partnercentral_selling.types.address._redact_sensitive(
            value["address"]
        )
    if "domain" in value:
        out["domain"] = "*** Sensitive Data Redacted ***"
    if "parent_company_name" in value:
        out["parent_company_name"] = "*** Sensitive Data Redacted ***"
    return out
