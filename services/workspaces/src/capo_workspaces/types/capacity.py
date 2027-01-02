"""Generated from Smithy shape ``com.amazonaws.workspaces#Capacity``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.desired_user_sessions


class Capacity(TypedDict, closed=True):
    desired_user_sessions: (
        "capo_workspaces.types.desired_user_sessions.DesiredUserSessions"
    )
    """<p>The desired number of user sessions for the WorkSpaces in the pool.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Capacity) -> dict:
    out: dict = {}
    out["DesiredUserSessions"] = value["desired_user_sessions"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Capacity) -> dict:
    out: dict = {}
    out["DesiredUserSessions"] = value["desired_user_sessions"]
    return out
