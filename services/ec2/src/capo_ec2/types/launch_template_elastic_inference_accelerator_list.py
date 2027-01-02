"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateElasticInferenceAcceleratorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_elastic_inference_accelerator

LaunchTemplateElasticInferenceAcceleratorList: TypeAlias = list[
    "capo_ec2.types.launch_template_elastic_inference_accelerator.LaunchTemplateElasticInferenceAccelerator"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateElasticInferenceAcceleratorList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.launch_template_elastic_inference_accelerator

        capo_ec2.types.launch_template_elastic_inference_accelerator._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
