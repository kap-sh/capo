"""Generated from Smithy shape ``com.amazonaws.qconnect#GuardrailPolicyResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.guardrail_policy_result

GuardrailPolicyResultList: TypeAlias = list[
    "capo_qconnect.types.guardrail_policy_result.GuardrailPolicyResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GuardrailPolicyResultList:
    import capo_qconnect.types.guardrail_policy_result

    out: GuardrailPolicyResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.guardrail_policy_result._deserialize_json(item))
    return out
