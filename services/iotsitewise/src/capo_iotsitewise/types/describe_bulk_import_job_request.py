"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribeBulkImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.workspace_name


class DescribeBulkImportJobRequest(TypedDict, closed=True):
    job_id: "capo_iotsitewise.types.id.ID"
    """<p>The ID of the job.</p>"""
    workspace_name: NotRequired["capo_iotsitewise.types.workspace_name.WorkspaceName"]
    """<p>The name of the workspace.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeBulkImportJobRequest) -> dict:
    out: dict = {}
    return out
