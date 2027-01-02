"""Generated from Smithy shape ``com.amazonaws.continuum#GetCodeIssueInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.environment_id
    import capo_continuum.types.issue_id


class GetCodeIssueInput(TypedDict, closed=True):
    environment_id: "capo_continuum.types.environment_id.EnvironmentId"
    """<p>The identifier of the environment.</p>"""
    issue_id: "capo_continuum.types.issue_id.IssueId"
    """<p>The identifier of the issue.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetCodeIssueInput) -> dict:
    out: dict = {}
    return out
