"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AccountCustomer``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.account_website_url
    import capo_partnercentral_selling.types.company_name
    import capo_partnercentral_selling.types.country_code
    import capo_partnercentral_selling.types.lead_industry


class AccountCustomer(TypedDict, closed=True):
    industry: NotRequired[
        "capo_partnercentral_selling.types.lead_industry.LeadIndustry"
    ]
    """<p>The industry classification of the customer company.</p>"""
    company_name: "capo_partnercentral_selling.types.company_name.CompanyName"
    """<p>The name of the customer company.</p>"""
    website_url: NotRequired[
        "capo_partnercentral_selling.types.account_website_url.AccountWebsiteUrl"
    ]
    """<p>The website URL of the customer company.</p>"""
    country_code: NotRequired[
        "capo_partnercentral_selling.types.country_code.CountryCode"
    ]
    """<p>The country of the customer company, as an ISO 3166-1 alpha-2 country code.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AccountCustomer) -> dict:
    out: dict = {}
    if "industry" in value:
        out["Industry"] = value["industry"]
    out["CompanyName"] = value["company_name"]
    if "website_url" in value:
        out["WebsiteUrl"] = value["website_url"]
    if "country_code" in value:
        import capo_partnercentral_selling.types.country_code

        out["CountryCode"] = (
            capo_partnercentral_selling.types.country_code._serialize_aws_json_1_0(
                value["country_code"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> AccountCustomer:
    out: AccountCustomer = {}  # type: ignore[typeddict-item]
    if data.get("Industry") is not None:
        out["industry"] = data["Industry"]
    if data.get("CompanyName") is not None:
        out["company_name"] = data["CompanyName"]
    else:
        out["company_name"] = ""
    if data.get("WebsiteUrl") is not None:
        out["website_url"] = data["WebsiteUrl"]
    if data.get("CountryCode") is not None:
        import capo_partnercentral_selling.types.country_code

        out["country_code"] = (
            capo_partnercentral_selling.types.country_code._deserialize_aws_json_1_0(
                data["CountryCode"]
            )
        )
    return out


def _redact_sensitive(value: AccountCustomer) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "company_name" in value:
        out["company_name"] = "*** Sensitive Data Redacted ***"
    if "website_url" in value:
        out["website_url"] = "*** Sensitive Data Redacted ***"
    if "country_code" in value:
        out["country_code"] = "*** Sensitive Data Redacted ***"
    return out
