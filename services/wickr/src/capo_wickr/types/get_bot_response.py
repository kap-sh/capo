"""Generated from Smithy shape ``com.amazonaws.wickr#GetBotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.bot_status
    import capo_wickr.types.generic_string


class GetBotResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The unique identifier of the bot.</p>"""
    display_name: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The display name of the bot that is visible to users.</p>"""
    username: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The username of the bot.</p>"""
    uname: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The unique username hash identifier for the bot.</p>"""
    pubkey: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The public key of the bot used for encryption.</p>"""
    status: NotRequired["capo_wickr.types.bot_status.BotStatus"]
    """<p>The current status of the bot (1 for pending, 2 for active).</p>"""
    group_id: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The ID of the security group to which the bot belongs.</p>"""
    has_challenge: NotRequired["bool"]
    """<p>Indicates whether the bot has a password set.</p>"""
    suspended: NotRequired["bool"]
    """<p>Indicates whether the bot is currently suspended.</p>"""
    last_login: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The timestamp of the bot's last login.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBotResponse:
    out: GetBotResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("uname") is not None:
        out["uname"] = data["uname"]
    if data.get("pubkey") is not None:
        out["pubkey"] = data["pubkey"]
    if data.get("status") is not None:
        import capo_wickr.types.bot_status

        out["status"] = capo_wickr.types.bot_status._deserialize_json(data["status"])
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    if data.get("hasChallenge") is not None:
        out["has_challenge"] = data["hasChallenge"]
    if data.get("suspended") is not None:
        out["suspended"] = data["suspended"]
    if data.get("lastLogin") is not None:
        out["last_login"] = data["lastLogin"]
    return out
