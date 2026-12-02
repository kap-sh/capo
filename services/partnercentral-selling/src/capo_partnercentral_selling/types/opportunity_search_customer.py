"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchCustomer``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.opportunity_search_account


class OpportunitySearchCustomer(TypedDict, closed=True):
    account: NotRequired[
        "capo_partnercentral_selling.types.opportunity_search_account.OpportunitySearchAccount"
    ]
    """<p>The end customer account details for the opportunity.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchCustomer) -> dict:
    out: dict = {}
    if "account" in value:
        import capo_partnercentral_selling.types.opportunity_search_account

        out["Account"] = (
            capo_partnercentral_selling.types.opportunity_search_account.serialize_aws_json_1_0(
                value["account"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchCustomer:
    out: OpportunitySearchCustomer = {}  # type: ignore[typeddict-item]
    if data.get("Account") is not None:
        import capo_partnercentral_selling.types.opportunity_search_account

        out["account"] = (
            capo_partnercentral_selling.types.opportunity_search_account.deserialize_aws_json_1_0(
                data["Account"]
            )
        )
    return out


def redact_sensitive(value: OpportunitySearchCustomer) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "account" in value:
        import capo_partnercentral_selling.types.opportunity_search_account

        out["account"] = (
            capo_partnercentral_selling.types.opportunity_search_account.redact_sensitive(
                value["account"]
            )
        )
    return out
