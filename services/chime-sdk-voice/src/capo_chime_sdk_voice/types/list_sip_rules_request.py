"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ListSipRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.next_token_string
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.result_max


class ListSipRulesRequest(TypedDict, closed=True):
    sip_media_application_id: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    ]
    """<p>The SIP media application ID.</p>"""
    max_results: NotRequired["capo_chime_sdk_voice.types.result_max.ResultMax"]
    """<p>The maximum number of results to return in a single call. Defaults to 100.</p>"""
    next_token: NotRequired[
        "capo_chime_sdk_voice.types.next_token_string.NextTokenString"
    ]
    """<p>The token used to return the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSipRulesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSipRulesRequest:
    out: ListSipRulesRequest = {}  # type: ignore[typeddict-item]
    if data.get("SipMediaApplicationId") is not None:
        out["sip_media_application_id"] = data["SipMediaApplicationId"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
