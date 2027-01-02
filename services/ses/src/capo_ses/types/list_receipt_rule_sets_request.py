"""Generated from Smithy shape ``com.amazonaws.ses#ListReceiptRuleSetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.next_token


class ListReceiptRuleSetsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ses.types.next_token.NextToken"]
    """<p>A token returned from a previous call to <code>ListReceiptRuleSets</code> to indicate the position in the receipt rule set list.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListReceiptRuleSetsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
