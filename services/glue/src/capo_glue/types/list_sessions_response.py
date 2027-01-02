"""Generated from Smithy shape ``com.amazonaws.glue#ListSessionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.orchestration_token
    import capo_glue.types.session_id_list
    import capo_glue.types.session_list


class ListSessionsResponse(TypedDict, closed=True):
    ids: NotRequired["capo_glue.types.session_id_list.SessionIdList"]
    """<p>Returns the ID of the session. </p>"""
    sessions: NotRequired["capo_glue.types.session_list.SessionList"]
    """<p>Returns the session object. </p>"""
    next_token: NotRequired["capo_glue.types.orchestration_token.OrchestrationToken"]
    """<p>The token for the next set of results, or null if there are no more result. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSessionsResponse:
    out: ListSessionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Ids") is not None:
        import capo_glue.types.session_id_list

        out["ids"] = capo_glue.types.session_id_list._deserialize_aws_json_1_1(
            data["Ids"]
        )
    if data.get("Sessions") is not None:
        import capo_glue.types.session_list

        out["sessions"] = capo_glue.types.session_list._deserialize_aws_json_1_1(
            data["Sessions"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
