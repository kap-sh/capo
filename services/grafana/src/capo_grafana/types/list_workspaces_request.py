"""Generated from Smithy shape ``com.amazonaws.grafana#ListWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_grafana.types.pagination_token


class ListWorkspacesRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of workspaces to include in the results.</p>"""
    next_token: NotRequired["capo_grafana.types.pagination_token.PaginationToken"]
    """<p>The token for the next set of workspaces to return. (You receive this token from a previous <code>ListWorkspaces</code> operation.)</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListWorkspacesRequest) -> dict:
    out: dict = {}
    return out
