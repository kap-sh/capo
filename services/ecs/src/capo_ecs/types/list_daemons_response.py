"""Generated from Smithy shape ``com.amazonaws.ecs#ListDaemonsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.daemon_summaries_list
    import capo_ecs.types.string


class ListDaemonsResponse(TypedDict, closed=True):
    daemon_summaries_list: NotRequired[
        "capo_ecs.types.daemon_summaries_list.DaemonSummariesList"
    ]
    """<p>The list of daemon summaries.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListDaemons</code> request. When the results of a <code>ListDaemons</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDaemonsResponse:
    out: ListDaemonsResponse = {}  # type: ignore[typeddict-item]
    if data.get("daemonSummariesList") is not None:
        import capo_ecs.types.daemon_summaries_list

        out["daemon_summaries_list"] = (
            capo_ecs.types.daemon_summaries_list._deserialize_aws_json_1_1(
                data["daemonSummariesList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
