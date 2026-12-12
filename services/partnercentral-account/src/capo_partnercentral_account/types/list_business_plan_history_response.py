"""Generated from Smithy shape ``com.amazonaws.partnercentralaccount#ListBusinessPlanHistoryResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_account.types.business_plan_history_entry_list
    import capo_partnercentral_account.types.next_token


class ListBusinessPlanHistoryResponse(TypedDict, closed=True):
    entries: "capo_partnercentral_account.types.business_plan_history_entry_list.BusinessPlanHistoryEntryList"
    """<p>The history entries on this page, newest first. The list is empty if no entry matches the request.</p>"""
    next_token: NotRequired["capo_partnercentral_account.types.next_token.NextToken"]
    """<p>The token for the next page of results. The response doesn't include this field when there are no more results.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListBusinessPlanHistoryResponse) -> dict:
    out: dict = {}
    import capo_partnercentral_account.types.business_plan_history_entry_list

    out["Entries"] = (
        capo_partnercentral_account.types.business_plan_history_entry_list.serialize_aws_json_1_0(
            value["entries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListBusinessPlanHistoryResponse:
    out: ListBusinessPlanHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Entries") is not None:
        import capo_partnercentral_account.types.business_plan_history_entry_list

        out["entries"] = (
            capo_partnercentral_account.types.business_plan_history_entry_list.deserialize_aws_json_1_0(
                data["Entries"]
            )
        )
    else:
        out["entries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: ListBusinessPlanHistoryResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "entries" in value:
        import capo_partnercentral_account.types.business_plan_history_entry_list

        out["entries"] = (
            capo_partnercentral_account.types.business_plan_history_entry_list.redact_sensitive(
                value["entries"]
            )
        )
    return out
