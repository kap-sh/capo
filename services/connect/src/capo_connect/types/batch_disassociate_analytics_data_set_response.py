"""Generated from Smithy shape ``com.amazonaws.connect#BatchDisassociateAnalyticsDataSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.data_set_ids
    import capo_connect.types.error_results


class BatchDisassociateAnalyticsDataSetResponse(TypedDict, closed=True):
    deleted: NotRequired["capo_connect.types.data_set_ids.DataSetIds"]
    """<p>An array of successfully disassociated dataset identifiers.</p>"""
    errors: NotRequired["capo_connect.types.error_results.ErrorResults"]
    """<p>A list of errors for any datasets not successfully removed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDisassociateAnalyticsDataSetResponse:
    out: BatchDisassociateAnalyticsDataSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Deleted") is not None:
        import capo_connect.types.data_set_ids

        out["deleted"] = capo_connect.types.data_set_ids._deserialize_json(
            data["Deleted"]
        )
    if data.get("Errors") is not None:
        import capo_connect.types.error_results

        out["errors"] = capo_connect.types.error_results._deserialize_json(
            data["Errors"]
        )
    return out
