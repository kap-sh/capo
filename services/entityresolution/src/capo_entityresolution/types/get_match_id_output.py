"""Generated from Smithy shape ``com.amazonaws.entityresolution#GetMatchIdOutput``."""

from typing_extensions import NotRequired, TypedDict


class GetMatchIdOutput(TypedDict, closed=True):
    match_id: NotRequired["str"]
    """<p>The unique identifiers for this group of match records.</p>"""
    match_rule: NotRequired["str"]
    """<p>The rule the record matched on.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMatchIdOutput:
    out: GetMatchIdOutput = {}  # type: ignore[typeddict-item]
    if data.get("matchId") is not None:
        out["match_id"] = data["matchId"]
    if data.get("matchRule") is not None:
        out["match_rule"] = data["matchRule"]
    return out
