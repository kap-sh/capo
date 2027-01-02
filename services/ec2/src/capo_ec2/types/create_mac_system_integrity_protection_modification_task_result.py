"""Generated from Smithy shape ``com.amazonaws.ec2#CreateMacSystemIntegrityProtectionModificationTaskResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.mac_modification_task


class CreateMacSystemIntegrityProtectionModificationTaskResult(TypedDict, closed=True):
    mac_modification_task: NotRequired[
        "capo_ec2.types.mac_modification_task.MacModificationTask"
    ]
    """<p>Information about the SIP modification task.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> CreateMacSystemIntegrityProtectionModificationTaskResult:
    out: CreateMacSystemIntegrityProtectionModificationTaskResult = {}  # type: ignore[typeddict-item]
    child_mac_modification_task = el.find("macModificationTask")
    if child_mac_modification_task is not None:
        import capo_ec2.types.mac_modification_task

        out["mac_modification_task"] = (
            capo_ec2.types.mac_modification_task._deserialize_ec2_query(
                child_mac_modification_task
            )
        )
    return out
