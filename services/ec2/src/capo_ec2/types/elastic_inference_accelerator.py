"""Generated from Smithy shape ``com.amazonaws.ec2#ElasticInferenceAccelerator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.elastic_inference_accelerator_count
    import capo_ec2.types.string


class ElasticInferenceAccelerator(TypedDict, closed=True):
    type: NotRequired["capo_ec2.types.string.String"]
    """<p> The type of elastic inference accelerator. The possible values are <code>eia1.medium</code>, <code>eia1.large</code>, <code>eia1.xlarge</code>, <code>eia2.medium</code>, <code>eia2.large</code>, and <code>eia2.xlarge</code>. </p>"""
    count: NotRequired[
        "capo_ec2.types.elastic_inference_accelerator_count.ElasticInferenceAcceleratorCount"
    ]
    """<p> The number of elastic inference accelerators to attach to the instance. </p> <p>Default: 1</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ElasticInferenceAccelerator, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "type" in value:
        pairs.append((f"{key_prefix}Type", str(value["type"])))
    if "count" in value:
        pairs.append((f"{key_prefix}Count", str(value["count"])))
