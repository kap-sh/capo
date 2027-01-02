"""Generated from Smithy shape ``com.amazonaws.sns#ListSubscriptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.next_token


class ListSubscriptionsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_sns.types.next_token.nextToken"]
    """<p>Token returned by the previous <code>ListSubscriptions</code> request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListSubscriptionsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
