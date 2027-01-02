"""Generated from Smithy shape ``com.amazonaws.lakeformation#UpdateTableStorageOptimizerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.result


class UpdateTableStorageOptimizerResponse(TypedDict, closed=True):
    result: NotRequired["capo_lakeformation.types.result.Result"]
    """<p>A response indicating the success of failure of the operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateTableStorageOptimizerResponse:
    out: UpdateTableStorageOptimizerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Result") is not None:
        out["result"] = data["Result"]
    return out
