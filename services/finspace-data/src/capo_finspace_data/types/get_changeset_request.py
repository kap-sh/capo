"""Generated from Smithy shape ``com.amazonaws.finspacedata#GetChangesetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.changeset_id
    import capo_finspace_data.types.dataset_id


class GetChangesetRequest(TypedDict, closed=True):
    dataset_id: "capo_finspace_data.types.dataset_id.DatasetId"
    """<p>The unique identifier for the FinSpace Dataset where the Changeset is created.</p>"""
    changeset_id: "capo_finspace_data.types.changeset_id.ChangesetId"
    """<p>The unique identifier of the Changeset for which to get data.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetChangesetRequest) -> dict:
    out: dict = {}
    return out
