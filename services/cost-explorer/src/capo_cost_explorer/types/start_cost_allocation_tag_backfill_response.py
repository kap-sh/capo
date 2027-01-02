"""Generated from Smithy shape ``com.amazonaws.costexplorer#StartCostAllocationTagBackfillResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_allocation_tag_backfill_request


class StartCostAllocationTagBackfillResponse(TypedDict, closed=True):
    backfill_request: NotRequired[
        "capo_cost_explorer.types.cost_allocation_tag_backfill_request.CostAllocationTagBackfillRequest"
    ]
    """<p> An object containing detailed metadata of your new backfill request. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartCostAllocationTagBackfillResponse:
    out: StartCostAllocationTagBackfillResponse = {}  # type: ignore[typeddict-item]
    if data.get("BackfillRequest") is not None:
        import capo_cost_explorer.types.cost_allocation_tag_backfill_request

        out["backfill_request"] = (
            capo_cost_explorer.types.cost_allocation_tag_backfill_request._deserialize_aws_json_1_1(
                data["BackfillRequest"]
            )
        )
    return out
