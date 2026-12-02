"""Generated from Smithy shape ``com.amazonaws.continuum#ListIntegrationsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token


class ListIntegrationsInput(TypedDict, closed=True):
    max_results: NotRequired["capo_continuum.types.max_results.MaxResults"]
    """Maximum number of integrations to return per page."""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """Pagination token returned by a previous call. Omit for the first request."""


# --- restJson1 ser/de ---
def serialize_json(value: ListIntegrationsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListIntegrationsInput:
    out: ListIntegrationsInput = {}  # type: ignore[typeddict-item]
    return out
