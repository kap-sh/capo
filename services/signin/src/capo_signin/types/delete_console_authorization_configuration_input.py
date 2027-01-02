"""Generated from Smithy shape ``com.amazonaws.signin#DeleteConsoleAuthorizationConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_signin.types.target_id


class DeleteConsoleAuthorizationConfigurationInput(TypedDict, closed=True):
    target_id: NotRequired["capo_signin.types.target_id.TargetId"]
    """Target account identifier"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteConsoleAuthorizationConfigurationInput) -> dict:
    out: dict = {}
    if "target_id" in value:
        out["targetId"] = value["target_id"]
    return out
