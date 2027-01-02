"""Generated from Smithy shape ``com.amazonaws.emr#ListBootstrapActionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.command_list
    import capo_emr.types.marker


class ListBootstrapActionsOutput(TypedDict, closed=True):
    bootstrap_actions: NotRequired["capo_emr.types.command_list.CommandList"]
    """<p>The bootstrap actions associated with the cluster.</p>"""
    marker: NotRequired["capo_emr.types.marker.Marker"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListBootstrapActionsOutput:
    out: ListBootstrapActionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("BootstrapActions") is not None:
        import capo_emr.types.command_list

        out["bootstrap_actions"] = (
            capo_emr.types.command_list._deserialize_aws_json_1_1(
                data["BootstrapActions"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
