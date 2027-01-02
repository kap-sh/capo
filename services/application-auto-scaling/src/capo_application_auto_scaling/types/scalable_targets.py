"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#ScalableTargets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.scalable_target

ScalableTargets: TypeAlias = list[
    "capo_application_auto_scaling.types.scalable_target.ScalableTarget"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ScalableTargets:
    import capo_application_auto_scaling.types.scalable_target

    out: ScalableTargets = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.scalable_target._deserialize_aws_json_1_1(
                item
            )
        )
    return out
