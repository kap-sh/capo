"""Generated from Smithy shape ``com.amazonaws.ses#ListTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.max_items
    import capo_ses.types.next_token


class ListTemplatesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_ses.types.next_token.NextToken"]
    """<p>A token returned from a previous call to <code>ListTemplates</code> to indicate the position in the list of email templates.</p>"""
    max_items: NotRequired["capo_ses.types.max_items.MaxItems"]
    """<p>The maximum number of templates to return. This value must be at least 1 and less than or equal to 100. If more than 100 items are requested, the page size will automatically set to 100. If you do not specify a value, 10 is the default page size. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ListTemplatesRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_items" in value:
        pairs.append((f"{key_prefix}MaxItems", str(value["max_items"])))
