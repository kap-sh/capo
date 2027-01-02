"""Generated from Smithy shape ``com.amazonaws.sns#ListTopicsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sns.types.next_token


class ListTopicsInput(TypedDict, closed=True):
    next_token: NotRequired["capo_sns.types.next_token.nextToken"]
    """<p>Token returned by the previous <code>ListTopics</code> request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListTopicsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
