"""Generated from Smithy shape ``com.amazonaws.osis#GetPipelineChangeProgressResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.change_progress_status_list


class GetPipelineChangeProgressResponse(TypedDict, closed=True):
    change_progress_statuses: NotRequired[
        "capo_osis.types.change_progress_status_list.ChangeProgressStatusList"
    ]
    """<p>The current status of the change happening on the pipeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPipelineChangeProgressResponse:
    out: GetPipelineChangeProgressResponse = {}  # type: ignore[typeddict-item]
    if data.get("ChangeProgressStatuses") is not None:
        import capo_osis.types.change_progress_status_list

        out["change_progress_statuses"] = (
            capo_osis.types.change_progress_status_list._deserialize_json(
                data["ChangeProgressStatuses"]
            )
        )
    return out
