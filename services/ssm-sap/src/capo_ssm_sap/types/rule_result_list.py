"""Generated from Smithy shape ``com.amazonaws.ssmsap#RuleResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_sap.types.rule_result

RuleResultList: TypeAlias = list["capo_ssm_sap.types.rule_result.RuleResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RuleResultList:
    import capo_ssm_sap.types.rule_result

    out: RuleResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_sap.types.rule_result._deserialize_json(item))
    return out
