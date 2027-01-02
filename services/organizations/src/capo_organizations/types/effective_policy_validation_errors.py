"""Generated from Smithy shape ``com.amazonaws.organizations#EffectivePolicyValidationErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.effective_policy_validation_error

EffectivePolicyValidationErrors: TypeAlias = list[
    "capo_organizations.types.effective_policy_validation_error.EffectivePolicyValidationError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EffectivePolicyValidationErrors:
    import capo_organizations.types.effective_policy_validation_error

    out: EffectivePolicyValidationErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_organizations.types.effective_policy_validation_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
