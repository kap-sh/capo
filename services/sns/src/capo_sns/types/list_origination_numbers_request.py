"""Generated from Smithy shape ``com.amazonaws.sns#ListOriginationNumbersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.max_items_list_origination_numbers
    import capo_sns.types.next_token


class ListOriginationNumbersRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_sns.types.next_token.nextToken"]
    """<p>Token that the previous <code>ListOriginationNumbers</code> request returns.</p>"""
    max_results: NotRequired[
        "capo_sns.types.max_items_list_origination_numbers.MaxItemsListOriginationNumbers"
    ]
    """<p>The maximum number of origination numbers to return.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListOriginationNumbersRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
