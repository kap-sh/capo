"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ValidatePolicyFindingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.validate_policy_finding

ValidatePolicyFindingList: TypeAlias = list[
    "capo_accessanalyzer.types.validate_policy_finding.ValidatePolicyFinding"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidatePolicyFindingList:
    import capo_accessanalyzer.types.validate_policy_finding

    out: ValidatePolicyFindingList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.validate_policy_finding._deserialize_json(item)
        )
    return out
