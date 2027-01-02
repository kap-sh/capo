"""Generated from Smithy shape ``com.amazonaws.iamtoolbox#PolicyOverrideList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam_toolbox.types.policy_override

PolicyOverrideList: TypeAlias = list[
    "capo_iam_toolbox.types.policy_override.PolicyOverride"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyOverrideList) -> list:
    import capo_iam_toolbox.types.policy_override

    out: list = []
    for item in value:
        out.append(capo_iam_toolbox.types.policy_override._serialize_json(item))
    return out
