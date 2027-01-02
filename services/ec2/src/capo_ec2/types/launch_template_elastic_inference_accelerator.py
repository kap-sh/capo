"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateElasticInferenceAccelerator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_elastic_inference_accelerator_count
    import capo_ec2.types.string


class LaunchTemplateElasticInferenceAccelerator(TypedDict, closed=True):
    type: NotRequired["capo_ec2.types.string.String"]
    """<p> The type of elastic inference accelerator. The possible values are eia1.medium, eia1.large, and eia1.xlarge. </p>"""
    count: NotRequired[
        "capo_ec2.types.launch_template_elastic_inference_accelerator_count.LaunchTemplateElasticInferenceAcceleratorCount"
    ]
    """<p>The number of elastic inference accelerators to attach to the instance. </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateElasticInferenceAccelerator,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        pairs.append((f"{key_prefix}Type", str(value["type"])))
    if "count" in value:
        pairs.append((f"{key_prefix}Count", str(value["count"])))
