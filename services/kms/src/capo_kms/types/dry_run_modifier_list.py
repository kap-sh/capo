"""Generated from Smithy shape ``com.amazonaws.kms#DryRunModifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.dry_run_modifier_type

DryRunModifierList: TypeAlias = list[
    "capo_kms.types.dry_run_modifier_type.DryRunModifierType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DryRunModifierList) -> list:
    import capo_kms.types.dry_run_modifier_type

    out: list = []
    for item in value:
        out.append(capo_kms.types.dry_run_modifier_type._serialize_aws_json_1_1(item))
    return out
