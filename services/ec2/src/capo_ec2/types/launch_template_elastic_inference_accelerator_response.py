"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateElasticInferenceAcceleratorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.string


class LaunchTemplateElasticInferenceAcceleratorResponse(TypedDict, closed=True):
    type: NotRequired["capo_ec2.types.string.String"]
    """<p>The type of elastic inference accelerator. The possible values are eia1.medium, eia1.large, and eia1.xlarge. </p>"""
    count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of elastic inference accelerators to attach to the instance. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> LaunchTemplateElasticInferenceAcceleratorResponse:
    out: LaunchTemplateElasticInferenceAcceleratorResponse = {}  # type: ignore[typeddict-item]
    child_type = el.find("type")
    if child_type is not None:
        out["type"] = str(child_type.text or "")
    child_count = el.find("count")
    if child_count is not None:
        out["count"] = int(child_count.text or "")
    return out
