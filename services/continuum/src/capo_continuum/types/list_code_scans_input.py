"""Generated from Smithy shape ``com.amazonaws.continuum#ListCodeScansInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_id
    import capo_continuum.types.max_results
    import capo_continuum.types.next_token


class ListCodeScansInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    max_results: NotRequired["capo_continuum.types.max_results.MaxResults"]
    """Maximum number of scans to return."""
    next_token: NotRequired["capo_continuum.types.next_token.NextToken"]
    """Pagination token returned by a prior request."""


# --- restJson1 ser/de ---
def _serialize_json(value: ListCodeScansInput) -> dict:
    out: dict = {}
    return out
