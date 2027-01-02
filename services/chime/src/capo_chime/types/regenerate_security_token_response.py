"""Generated from Smithy shape ``com.amazonaws.chime#RegenerateSecurityTokenResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.bot


class RegenerateSecurityTokenResponse(TypedDict, closed=True):
    bot: NotRequired["capo_chime.types.bot.Bot"]
    """<p>A resource that allows Enterprise account administrators to configure an interface that receives events from Amazon Chime.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegenerateSecurityTokenResponse:
    out: RegenerateSecurityTokenResponse = {}  # type: ignore[typeddict-item]
    if data.get("Bot") is not None:
        import capo_chime.types.bot

        out["bot"] = capo_chime.types.bot._deserialize_json(data["Bot"])
    return out


def _redact_sensitive(value: RegenerateSecurityTokenResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "bot" in value:
        import capo_chime.types.bot

        out["bot"] = capo_chime.types.bot._redact_sensitive(value["bot"])
    return out
