"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AccessRuleCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.access_rule_operator


class AccessRuleCondition(TypedDict, closed=True):
    key: "str"
    """<p>The name of the user claim to evaluate.</p>"""
    operator: NotRequired[
        "capo_amplifygen3.types.access_rule_operator.AccessRuleOperator"
    ]
    """<p>The operator used to compare the claim value.</p>"""
    value: "str"
    """<p>The value to compare the claim against.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AccessRuleCondition) -> dict:
    out: dict = {}
    out["Key"] = value["key"]
    if "operator" in value:
        import capo_amplifygen3.types.access_rule_operator

        out["Operator"] = capo_amplifygen3.types.access_rule_operator._serialize_json(
            value["operator"]
        )
    out["Value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> AccessRuleCondition:
    out: AccessRuleCondition = {}  # type: ignore[typeddict-item]
    if data.get("Key") is not None:
        out["key"] = data["Key"]
    else:
        out["key"] = ""
    if data.get("Operator") is not None:
        import capo_amplifygen3.types.access_rule_operator

        out["operator"] = capo_amplifygen3.types.access_rule_operator._deserialize_json(
            data["Operator"]
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    return out
