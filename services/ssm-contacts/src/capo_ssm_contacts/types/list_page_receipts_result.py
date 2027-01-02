"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#ListPageReceiptsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_contacts.types.pagination_token
    import capo_ssm_contacts.types.receipts_list


class ListPageReceiptsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ssm_contacts.types.pagination_token.PaginationToken"]
    """<p>The pagination token to continue to the next page of results.</p>"""
    receipts: NotRequired["capo_ssm_contacts.types.receipts_list.ReceiptsList"]
    """<p>A list of each acknowledgement.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListPageReceiptsResult:
    out: ListPageReceiptsResult = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Receipts") is not None:
        import capo_ssm_contacts.types.receipts_list

        out["receipts"] = (
            capo_ssm_contacts.types.receipts_list._deserialize_aws_json_1_1(
                data["Receipts"]
            )
        )
    return out
