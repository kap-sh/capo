"""Generated from Smithy shape ``com.amazonaws.autoscaling#DeleteAutoScalingGroupType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.force_delete
    import capo_auto_scaling.types.xml_string_max_len255


class DeleteAutoScalingGroupType(TypedDict, closed=True):
    auto_scaling_group_name: NotRequired[
        "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
    ]
    """<p>The name of the Auto Scaling group.</p>"""
    force_delete: NotRequired["capo_auto_scaling.types.force_delete.ForceDelete"]
    """<p>Specifies that the group is to be deleted along with all instances associated with the group, without waiting for all instances to be terminated. This action also deletes any outstanding lifecycle actions associated with the group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteAutoScalingGroupType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_scaling_group_name" in value:
        pairs.append(
            (f"{key_prefix}AutoScalingGroupName", str(value["auto_scaling_group_name"]))
        )
    if "force_delete" in value:
        pairs.append(
            (f"{key_prefix}ForceDelete", "true" if value["force_delete"] else "false")
        )
