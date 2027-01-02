"""Generated from Smithy shape ``com.amazonaws.osis#PipelineStatusReason``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.string


class PipelineStatusReason(TypedDict, closed=True):
    description: NotRequired["capo_osis.types.string.String"]
    """<p>A description of why a pipeline has a certain status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineStatusReason:
    out: PipelineStatusReason = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
