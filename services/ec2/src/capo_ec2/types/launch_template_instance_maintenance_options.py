"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceMaintenanceOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_auto_recovery_state


class LaunchTemplateInstanceMaintenanceOptions(TypedDict, closed=True):
    auto_recovery: NotRequired[
        "capo_ec2.types.launch_template_auto_recovery_state.LaunchTemplateAutoRecoveryState"
    ]
    """<p>Disables the automatic recovery behavior of your instance or sets it to default.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateInstanceMaintenanceOptions:
    out: LaunchTemplateInstanceMaintenanceOptions = {}  # type: ignore[typeddict-item]
    child_auto_recovery = el.find("autoRecovery")
    if child_auto_recovery is not None:
        import capo_ec2.types.launch_template_auto_recovery_state

        out["auto_recovery"] = (
            capo_ec2.types.launch_template_auto_recovery_state._deserialize_ec2_query(
                child_auto_recovery
            )
        )
    return out
