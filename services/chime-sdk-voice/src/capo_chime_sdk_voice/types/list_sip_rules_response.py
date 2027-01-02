"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ListSipRulesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.next_token_string
    import capo_chime_sdk_voice.types.sip_rule_list


class ListSipRulesResponse(TypedDict, closed=True):
    sip_rules: NotRequired["capo_chime_sdk_voice.types.sip_rule_list.SipRuleList"]
    """<p>The list of SIP rules and details.</p>"""
    next_token: NotRequired[
        "capo_chime_sdk_voice.types.next_token_string.NextTokenString"
    ]
    """<p>The token used to return the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSipRulesResponse:
    out: ListSipRulesResponse = {}  # type: ignore[typeddict-item]
    if data.get("SipRules") is not None:
        import capo_chime_sdk_voice.types.sip_rule_list

        out["sip_rules"] = capo_chime_sdk_voice.types.sip_rule_list._deserialize_json(
            data["SipRules"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
