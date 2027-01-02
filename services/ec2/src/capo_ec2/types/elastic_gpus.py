"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticGpus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.elastic_gpu_health
    import capo_ec2.types.elastic_gpu_state
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class ElasticGpus(TypedDict, closed=True):
    elastic_gpu_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the Elastic Graphics accelerator.</p>"""
    availability_zone: NotRequired["capo_ec2.types.string.String"]
    """<p>The Availability Zone in the which the Elastic Graphics accelerator resides.</p>"""
    elastic_gpu_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of Elastic Graphics accelerator.</p>"""
    elastic_gpu_health: NotRequired[
        "capo_ec2.types.elastic_gpu_health.ElasticGpuHealth"
    ]
    """<p>The status of the Elastic Graphics accelerator.</p>"""
    elastic_gpu_state: NotRequired["capo_ec2.types.elastic_gpu_state.ElasticGpuState"]
    """<p>The state of the Elastic Graphics accelerator.</p>"""
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the instance to which the Elastic Graphics accelerator is attached.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>The tags assigned to the Elastic Graphics accelerator.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ElasticGpus:
    out: ElasticGpus = {}  # type: ignore[typeddict-item]
    child_elastic_gpu_id = el.find("elasticGpuId")
    if child_elastic_gpu_id is not None:
        out["elastic_gpu_id"] = str(child_elastic_gpu_id.text or "")
    child_availability_zone = el.find("availabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_elastic_gpu_type = el.find("elasticGpuType")
    if child_elastic_gpu_type is not None:
        out["elastic_gpu_type"] = str(child_elastic_gpu_type.text or "")
    child_elastic_gpu_health = el.find("elasticGpuHealth")
    if child_elastic_gpu_health is not None:
        import capo_ec2.types.elastic_gpu_health

        out["elastic_gpu_health"] = (
            capo_ec2.types.elastic_gpu_health._deserialize_ec2_query(
                child_elastic_gpu_health
            )
        )
    child_elastic_gpu_state = el.find("elasticGpuState")
    if child_elastic_gpu_state is not None:
        import capo_ec2.types.elastic_gpu_state

        out["elastic_gpu_state"] = (
            capo_ec2.types.elastic_gpu_state._deserialize_ec2_query(
                child_elastic_gpu_state
            )
        )
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    return out
