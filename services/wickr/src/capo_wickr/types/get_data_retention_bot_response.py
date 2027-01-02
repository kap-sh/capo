"""Generated from Smithy shape ``com.amazonaws.wickr#GetDataRetentionBotResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string


class GetDataRetentionBotResponse(TypedDict, closed=True):
    bot_name: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The name of the data retention bot.</p>"""
    bot_exists: NotRequired["bool"]
    """<p>Indicates whether a data retention bot exists in the network.</p>"""
    is_bot_active: NotRequired["bool"]
    """<p>Indicates whether the data retention bot is active and operational.</p>"""
    is_data_retention_bot_registered: NotRequired["bool"]
    """<p>Indicates whether the data retention bot has been registered with the network.</p>"""
    is_data_retention_service_enabled: NotRequired["bool"]
    """<p>Indicates whether the data retention service is enabled for the network.</p>"""
    is_pubkey_msg_acked: NotRequired["bool"]
    """<p>Indicates whether the public key message has been acknowledged by the bot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataRetentionBotResponse:
    out: GetDataRetentionBotResponse = {}  # type: ignore[typeddict-item]
    if data.get("botName") is not None:
        out["bot_name"] = data["botName"]
    if data.get("botExists") is not None:
        out["bot_exists"] = data["botExists"]
    if data.get("isBotActive") is not None:
        out["is_bot_active"] = data["isBotActive"]
    if data.get("isDataRetentionBotRegistered") is not None:
        out["is_data_retention_bot_registered"] = data["isDataRetentionBotRegistered"]
    if data.get("isDataRetentionServiceEnabled") is not None:
        out["is_data_retention_service_enabled"] = data["isDataRetentionServiceEnabled"]
    if data.get("isPubkeyMsgAcked") is not None:
        out["is_pubkey_msg_acked"] = data["isPubkeyMsgAcked"]
    return out
