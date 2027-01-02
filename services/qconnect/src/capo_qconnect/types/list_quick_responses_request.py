"""Generated from Smithy shape ``com.amazonaws.qconnect#ListQuickResponsesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.max_results
    import capo_qconnect.types.non_empty_string
    import capo_qconnect.types.uuid_or_arn


class ListQuickResponsesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_qconnect.types.non_empty_string.NonEmptyString"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_qconnect.types.max_results.MaxResults"]
    """<p>The maximum number of results to return per page.</p>"""
    knowledge_base_id: "capo_qconnect.types.uuid_or_arn.UuidOrArn"
    """<p>The identifier of the knowledge base. Can be either the ID or the ARN. URLs cannot contain the ARN.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListQuickResponsesRequest) -> dict:
    out: dict = {}
    return out
