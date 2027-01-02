"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticGpuSpecificationResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.elastic_gpu_specification_response

ElasticGpuSpecificationResponseList: TypeAlias = list[
    "capo_ec2.types.elastic_gpu_specification_response.ElasticGpuSpecificationResponse"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ElasticGpuSpecificationResponseList:
    import capo_ec2.types.elastic_gpu_specification_response

    out: ElasticGpuSpecificationResponseList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.elastic_gpu_specification_response._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ElasticGpuSpecificationResponseList:
    import capo_ec2.types.elastic_gpu_specification_response

    out: ElasticGpuSpecificationResponseList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.elastic_gpu_specification_response._deserialize_ec2_query(
                child
            )
        )
    return out
