"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceExportDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.export_environment
    import capo_ec2.types.string


class InstanceExportDetails(TypedDict, closed=True):
    instance_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the resource being exported.</p>"""
    target_environment: NotRequired[
        "capo_ec2.types.export_environment.ExportEnvironment"
    ]
    """<p>The target virtualization environment.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceExportDetails:
    out: InstanceExportDetails = {}  # type: ignore[typeddict-item]
    child_instance_id = el.find("instanceId")
    if child_instance_id is not None:
        out["instance_id"] = str(child_instance_id.text or "")
    child_target_environment = el.find("targetEnvironment")
    if child_target_environment is not None:
        import capo_ec2.types.export_environment

        out["target_environment"] = (
            capo_ec2.types.export_environment._deserialize_ec2_query(
                child_target_environment
            )
        )
    return out
