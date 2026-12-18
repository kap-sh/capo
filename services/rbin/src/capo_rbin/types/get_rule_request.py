"""Generated from Smithy shape ``com.amazonaws.rbin#GetRuleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rbin.types.rule_identifier


class GetRuleRequest(TypedDict, closed=True):
    identifier: "capo_rbin.types.rule_identifier.RuleIdentifier"
    """<p>The unique ID of the retention rule.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRuleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRuleRequest:
    out: GetRuleRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    return out
