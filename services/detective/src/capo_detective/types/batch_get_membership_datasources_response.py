"""Generated from Smithy shape ``com.amazonaws.detective#BatchGetMembershipDatasourcesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.membership_datasources_list
    import capo_detective.types.unprocessed_graph_list


class BatchGetMembershipDatasourcesResponse(TypedDict, closed=True):
    membership_datasources: NotRequired[
        "capo_detective.types.membership_datasources_list.MembershipDatasourcesList"
    ]
    """<p>Details on the data source package history for an member of the behavior graph.</p>"""
    unprocessed_graphs: NotRequired[
        "capo_detective.types.unprocessed_graph_list.UnprocessedGraphList"
    ]
    """<p>Graphs that data source package information could not be retrieved for.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetMembershipDatasourcesResponse:
    out: BatchGetMembershipDatasourcesResponse = {}  # type: ignore[typeddict-item]
    if data.get("MembershipDatasources") is not None:
        import capo_detective.types.membership_datasources_list

        out["membership_datasources"] = (
            capo_detective.types.membership_datasources_list._deserialize_json(
                data["MembershipDatasources"]
            )
        )
    if data.get("UnprocessedGraphs") is not None:
        import capo_detective.types.unprocessed_graph_list

        out["unprocessed_graphs"] = (
            capo_detective.types.unprocessed_graph_list._deserialize_json(
                data["UnprocessedGraphs"]
            )
        )
    return out
