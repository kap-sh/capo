"""Generated from Smithy shape ``com.amazonaws.emr#StartSessionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.arn_type
    import capo_emr.types.cluster_id
    import capo_emr.types.session_id
    import capo_emr.types.session_state
    import capo_emr.types.xml_string_max_len256


class StartSessionOutput(TypedDict, closed=True):
    id: NotRequired["capo_emr.types.session_id.SessionId"]
    """<p>The output contains the ID of the session.</p>"""
    cluster_id: NotRequired["capo_emr.types.cluster_id.ClusterId"]
    """<p>The ID of the cluster that the session was started on.</p>"""
    arn: NotRequired["capo_emr.types.arn_type.ArnType"]
    """<p>The output contains the ARN of the session.</p>"""
    account_id: NotRequired["capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"]
    """<p>The Amazon Web Services account ID that owns the session.</p>"""
    state: NotRequired["capo_emr.types.session_state.SessionState"]
    """<p>The state of the session at the time the request returned. When a session is first created, it enters the <code>SUBMITTED</code> state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartSessionOutput:
    out: StartSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("ClusterId") is not None:
        out["cluster_id"] = data["ClusterId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("State") is not None:
        import capo_emr.types.session_state

        out["state"] = capo_emr.types.session_state._deserialize_aws_json_1_1(
            data["State"]
        )
    return out
