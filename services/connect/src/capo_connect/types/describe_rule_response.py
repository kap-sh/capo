"""Generated from Smithy shape ``com.amazonaws.connect#DescribeRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connect.types.rule


class DescribeRuleResponse(TypedDict, closed=True):
    rule: "capo_connect.types.rule.Rule"
    """<p>Information about the rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRuleResponse:
    out: DescribeRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("Rule") is not None:
        import capo_connect.types.rule

        out["rule"] = capo_connect.types.rule._deserialize_json(data["Rule"])
    else:
        raise DeserializationError("DescribeRuleResponse.rule required")
    return out
