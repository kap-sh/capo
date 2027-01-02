"""Generated from Smithy shape ``com.amazonaws.omics#BatchDeleteReadSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.read_set_batch_error_list


class BatchDeleteReadSetResponse(TypedDict, closed=True):
    errors: NotRequired[
        "capo_omics.types.read_set_batch_error_list.ReadSetBatchErrorList"
    ]
    """<p>Errors returned by individual delete operations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchDeleteReadSetResponse:
    out: BatchDeleteReadSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("errors") is not None:
        import capo_omics.types.read_set_batch_error_list

        out["errors"] = capo_omics.types.read_set_batch_error_list._deserialize_json(
            data["errors"]
        )
    return out
