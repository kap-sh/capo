"""Generated from Smithy shape ``com.amazonaws.billing#ListEnterpriseSupportLinkedAccountChargesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_billing.types.linked_account_charge_list
    import capo_billing.types.page_token


class ListEnterpriseSupportLinkedAccountChargesResponse(TypedDict, closed=True):
    linked_account: (
        "capo_billing.types.linked_account_charge_list.LinkedAccountChargeList"
    )
    """<p>The list of Enterprise Support charges per linked account.</p>"""
    next_token: NotRequired["capo_billing.types.page_token.PageToken"]
    """<p>The pagination token for the next page of results.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> ListEnterpriseSupportLinkedAccountChargesResponse:
    out: ListEnterpriseSupportLinkedAccountChargesResponse = {}  # type: ignore[typeddict-item]
    if data.get("linkedAccount") is not None:
        import capo_billing.types.linked_account_charge_list

        out["linked_account"] = (
            capo_billing.types.linked_account_charge_list._deserialize_aws_json_1_0(
                data["linkedAccount"]
            )
        )
    else:
        out["linked_account"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
