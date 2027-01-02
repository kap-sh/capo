"""Generated from Smithy shape ``com.amazonaws.launchwizard#ListWorkloadsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.next_token
    import capo_launch_wizard.types.workload_data_summary_list


class ListWorkloadsOutput(TypedDict, closed=True):
    workloads: NotRequired[
        "capo_launch_wizard.types.workload_data_summary_list.WorkloadDataSummaryList"
    ]
    """<p>Information about the workloads.</p>"""
    next_token: NotRequired["capo_launch_wizard.types.next_token.NextToken"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListWorkloadsOutput:
    out: ListWorkloadsOutput = {}  # type: ignore[typeddict-item]
    if data.get("workloads") is not None:
        import capo_launch_wizard.types.workload_data_summary_list

        out["workloads"] = (
            capo_launch_wizard.types.workload_data_summary_list._deserialize_json(
                data["workloads"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
