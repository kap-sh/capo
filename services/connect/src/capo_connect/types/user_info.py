"""Generated from Smithy shape ``com.amazonaws.connect#UserInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.agent_resource_id


class UserInfo(TypedDict, closed=True):
    user_id: NotRequired["capo_connect.types.agent_resource_id.AgentResourceId"]
    """<p>The user identifier for the contact.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserInfo) -> dict:
    out: dict = {}
    if "user_id" in value:
        out["UserId"] = value["user_id"]
    return out
