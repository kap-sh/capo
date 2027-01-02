"""Generated from Smithy shape ``com.amazonaws.bedrock#ListGuardrailsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.guardrail_identifier
    import capo_bedrock.types.max_results
    import capo_bedrock.types.pagination_token


class ListGuardrailsRequest(TypedDict, closed=True):
    guardrail_identifier: NotRequired[
        "capo_bedrock.types.guardrail_identifier.GuardrailIdentifier"
    ]
    """<p>The unique identifier of the guardrail. This can be an ID or the ARN.</p>"""
    max_results: NotRequired["capo_bedrock.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response.</p>"""
    next_token: NotRequired["capo_bedrock.types.pagination_token.PaginationToken"]
    """<p>If there are more results than were returned in the response, the response returns a <code>nextToken</code> that you can send in another <code>ListGuardrails</code> request to see the next batch of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListGuardrailsRequest) -> dict:
    out: dict = {}
    return out
