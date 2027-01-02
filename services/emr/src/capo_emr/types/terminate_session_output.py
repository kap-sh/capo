"""Generated from Smithy shape ``com.amazonaws.emr#TerminateSessionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cluster_id
    import capo_emr.types.session_id
    import capo_emr.types.session_state


class TerminateSessionOutput(TypedDict, closed=True):
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>The ID of the cluster that the session belonged to.</p>"""
    session_id: NotRequired["capo_emr.types.session_id.SessionId"]
    """<p>The ID of the terminated session.</p>"""
    state: NotRequired["capo_emr.types.session_state.SessionState"]
    """<p>The state of the session after the terminate request has been accepted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TerminateSessionOutput:
    out: TerminateSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    if data.get("SessionId") is not None:
        out["session_id"] = data["SessionId"]
    if data.get("State") is not None:
        import capo_emr.types.session_state

        out["state"] = capo_emr.types.session_state._deserialize_aws_json_1_1(
            data["State"]
        )
    return out
