"""Generated from Smithy shape ``com.amazonaws.glue#GetClassifiersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.page_size
    import capo_glue.types.token


class GetClassifiersRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_glue.types.page_size.PageSize"]
    """<p>The size of the list to return (optional).</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>An optional continuation token.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetClassifiersRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
