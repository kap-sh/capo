"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchProject``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.apn_programs
    import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list
    import capo_partnercentral_selling.types.pii_string


class OpportunitySearchProject(TypedDict, closed=True):
    title: NotRequired["capo_partnercentral_selling.types.pii_string.PiiString"]
    """<p>The partner opportunity name.</p>"""
    apn_programs: NotRequired[
        "capo_partnercentral_selling.types.apn_programs.ApnPrograms"
    ]
    """<p>The AWS Partner Network (APN) programs associated with the opportunity's products or services.</p>"""
    expected_customer_spend: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list.OpportunitySearchExpectedCustomerSpendList"
    ]
    """<p>The estimated AWS monthly recurring revenue (MRR): amount and currency only.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchProject) -> dict:
    out: dict = {}
    if "title" in value:
        out["Title"] = value["title"]
    if "apn_programs" in value:
        import capo_partnercentral_selling.types.apn_programs

        out["ApnPrograms"] = (
            capo_partnercentral_selling.types.apn_programs.serialize_aws_json_1_0(
                value["apn_programs"]
            )
        )
    if "expected_customer_spend" in value:
        import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list

        out["ExpectedCustomerSpend"] = (
            capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list.serialize_aws_json_1_0(
                value["expected_customer_spend"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchProject:
    out: OpportunitySearchProject = {}  # type: ignore[typeddict-item]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    if data.get("ApnPrograms") is not None:
        import capo_partnercentral_selling.types.apn_programs

        out["apn_programs"] = (
            capo_partnercentral_selling.types.apn_programs.deserialize_aws_json_1_0(
                data["ApnPrograms"]
            )
        )
    if data.get("ExpectedCustomerSpend") is not None:
        import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list

        out["expected_customer_spend"] = (
            capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list.deserialize_aws_json_1_0(
                data["ExpectedCustomerSpend"]
            )
        )
    return out


def redact_sensitive(value: OpportunitySearchProject) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "title" in value:
        out["title"] = "*** Sensitive Data Redacted ***"
    if "expected_customer_spend" in value:
        import capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list

        out["expected_customer_spend"] = (
            capo_partnercentral_selling.types.opportunity_search_expected_customer_spend_list.redact_sensitive(
                value["expected_customer_spend"]
            )
        )
    return out
