"""Generated from Smithy shape ``com.amazonaws.omics#DeleteRunGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_omics.types.run_group_id


class DeleteRunGroupRequest(TypedDict, closed=True):
    id: "capo_omics.types.run_group_id.RunGroupId"
    """<p>The run group's ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteRunGroupRequest) -> dict:
    out: dict = {}
    return out
