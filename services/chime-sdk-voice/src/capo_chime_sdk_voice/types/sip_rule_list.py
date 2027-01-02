"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SipRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.sip_rule

SipRuleList: TypeAlias = list["capo_chime_sdk_voice.types.sip_rule.SipRule"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SipRuleList:
    import capo_chime_sdk_voice.types.sip_rule

    out: SipRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime_sdk_voice.types.sip_rule._deserialize_json(item))
    return out
