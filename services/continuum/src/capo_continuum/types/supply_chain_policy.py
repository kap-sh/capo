"""Generated from Smithy shape ``com.amazonaws.continuum#SupplyChainPolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.policy_description
    import capo_continuum.types.policy_name
    import capo_continuum.types.rule_list


class SupplyChainPolicy(TypedDict, closed=True):
    name: "capo_continuum.types.policy_name.PolicyName"
    """<p>The display name of the policy.</p>"""
    description: NotRequired[
        "capo_continuum.types.policy_description.PolicyDescription"
    ]
    """<p>A description of the policy.</p>"""
    rules: "capo_continuum.types.rule_list.RuleList"
    """<p>The deny rules of the policy, from 1 to 5.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SupplyChainPolicy) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_continuum.types.rule_list

    out["rules"] = capo_continuum.types.rule_list._serialize_json(value["rules"])
    return out


def _deserialize_json(data: dict) -> SupplyChainPolicy:
    out: SupplyChainPolicy = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("rules") is not None:
        import capo_continuum.types.rule_list

        out["rules"] = capo_continuum.types.rule_list._deserialize_json(data["rules"])
    else:
        out["rules"] = []
    return out
