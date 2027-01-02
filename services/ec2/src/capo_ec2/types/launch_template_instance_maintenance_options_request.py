"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateInstanceMaintenanceOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_auto_recovery_state


class LaunchTemplateInstanceMaintenanceOptionsRequest(TypedDict, closed=True):
    auto_recovery: NotRequired[
        "capo_ec2.types.launch_template_auto_recovery_state.LaunchTemplateAutoRecoveryState"
    ]
    """<p>Disables the automatic recovery behavior of your instance or sets it to default. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-recover.html#instance-configuration-recovery">Simplified automatic recovery</a>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: LaunchTemplateInstanceMaintenanceOptionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "auto_recovery" in value:
        import capo_ec2.types.launch_template_auto_recovery_state

        capo_ec2.types.launch_template_auto_recovery_state._serialize_ec2_query(
            value["auto_recovery"], pairs, f"{key_prefix}AutoRecovery"
        )
