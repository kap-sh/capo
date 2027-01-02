"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateElasticInferenceAcceleratorResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_elastic_inference_accelerator_response

LaunchTemplateElasticInferenceAcceleratorResponseList: TypeAlias = list[
    "capo_ec2.types.launch_template_elastic_inference_accelerator_response.LaunchTemplateElasticInferenceAcceleratorResponse"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> LaunchTemplateElasticInferenceAcceleratorResponseList:
    import capo_ec2.types.launch_template_elastic_inference_accelerator_response

    out: LaunchTemplateElasticInferenceAcceleratorResponseList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.launch_template_elastic_inference_accelerator_response._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> LaunchTemplateElasticInferenceAcceleratorResponseList:
    import capo_ec2.types.launch_template_elastic_inference_accelerator_response

    out: LaunchTemplateElasticInferenceAcceleratorResponseList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.launch_template_elastic_inference_accelerator_response._deserialize_ec2_query(
                child
            )
        )
    return out
