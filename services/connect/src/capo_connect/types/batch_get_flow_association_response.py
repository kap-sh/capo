"""Generated from Smithy shape ``com.amazonaws.connect#BatchGetFlowAssociationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.flow_association_summary_list


class BatchGetFlowAssociationResponse(TypedDict, closed=True):
    flow_association_summary_list: NotRequired[
        "capo_connect.types.flow_association_summary_list.FlowAssociationSummaryList"
    ]
    """<p>Information about flow associations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetFlowAssociationResponse:
    out: BatchGetFlowAssociationResponse = {}  # type: ignore[typeddict-item]
    if data.get("FlowAssociationSummaryList") is not None:
        import capo_connect.types.flow_association_summary_list

        out["flow_association_summary_list"] = (
            capo_connect.types.flow_association_summary_list._deserialize_json(
                data["FlowAssociationSummaryList"]
            )
        )
    return out
