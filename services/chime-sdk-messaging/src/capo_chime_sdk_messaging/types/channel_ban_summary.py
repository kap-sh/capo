"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ChannelBanSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.identity


class ChannelBanSummary(TypedDict, closed=True):
    member: NotRequired["capo_chime_sdk_messaging.types.identity.Identity"]
    """<p>The member being banned from a channel.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelBanSummary:
    out: ChannelBanSummary = {}  # type: ignore[typeddict-item]
    if data.get("Member") is not None:
        import capo_chime_sdk_messaging.types.identity

        out["member"] = capo_chime_sdk_messaging.types.identity._deserialize_json(
            data["Member"]
        )
    return out


def _redact_sensitive(value: ChannelBanSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "member" in value:
        import capo_chime_sdk_messaging.types.identity

        out["member"] = capo_chime_sdk_messaging.types.identity._redact_sensitive(
            value["member"]
        )
    return out
