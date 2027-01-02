"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetSipRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_rule


class GetSipRuleResponse(TypedDict, closed=True):
    sip_rule: NotRequired["capo_chime_sdk_voice.types.sip_rule.SipRule"]
    """<p>The SIP rule details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSipRuleResponse:
    out: GetSipRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("SipRule") is not None:
        import capo_chime_sdk_voice.types.sip_rule

        out["sip_rule"] = capo_chime_sdk_voice.types.sip_rule._deserialize_json(
            data["SipRule"]
        )
    return out
