"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#IndexStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.error_details
    import capo_resource_explorer_2.types.index
    import capo_resource_explorer_2.types.operation_status


class IndexStatus(TypedDict, closed=True):
    status: NotRequired[
        "capo_resource_explorer_2.types.operation_status.OperationStatus"
    ]
    """<p>The current status of the index operation. Valid values are <code>SUCCEEDED</code>, <code>FAILED</code>, <code>IN_PROGRESS</code>, or <code>SKIPPED</code>.</p>"""
    index: NotRequired["capo_resource_explorer_2.types.index.Index"]
    error_details: NotRequired[
        "capo_resource_explorer_2.types.error_details.ErrorDetails"
    ]
    """<p>Details about any error that occurred during the index operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IndexStatus:
    out: IndexStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("Index") is not None:
        import capo_resource_explorer_2.types.index

        out["index"] = capo_resource_explorer_2.types.index._deserialize_json(
            data["Index"]
        )
    if data.get("ErrorDetails") is not None:
        import capo_resource_explorer_2.types.error_details

        out["error_details"] = (
            capo_resource_explorer_2.types.error_details._deserialize_json(
                data["ErrorDetails"]
            )
        )
    return out
