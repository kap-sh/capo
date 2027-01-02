"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#NotScaledReasons``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.not_scaled_reason

NotScaledReasons: TypeAlias = list[
    "capo_application_auto_scaling.types.not_scaled_reason.NotScaledReason"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NotScaledReasons:
    import capo_application_auto_scaling.types.not_scaled_reason

    out: NotScaledReasons = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.not_scaled_reason._deserialize_aws_json_1_1(
                item
            )
        )
    return out
