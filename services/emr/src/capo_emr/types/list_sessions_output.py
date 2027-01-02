"""Generated from Smithy shape ``com.amazonaws.emr#ListSessionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.session_list
    import capo_emr.types.string


class ListSessionsOutput(TypedDict, closed=True):
    sessions: NotRequired["capo_emr.types.session_list.SessionList"]
    """<p>The sessions that match the request.</p>"""
    next_token: NotRequired["capo_emr.types.string.String"]
    """<p>The pagination token to use in a subsequent <code>ListSessions</code> call to retrieve the next page of results. This field is absent when there are no more results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSessionsOutput:
    out: ListSessionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Sessions") is not None:
        import capo_emr.types.session_list

        out["sessions"] = capo_emr.types.session_list._deserialize_aws_json_1_1(
            data["Sessions"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
