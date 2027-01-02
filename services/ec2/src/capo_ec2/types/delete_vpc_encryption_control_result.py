"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVpcEncryptionControlResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc_encryption_control


class DeleteVpcEncryptionControlResult(TypedDict, closed=True):
    vpc_encryption_control: NotRequired[
        "capo_ec2.types.vpc_encryption_control.VpcEncryptionControl"
    ]
    """<p>Information about the deleted VPC Encryption Control configuration.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteVpcEncryptionControlResult:
    out: DeleteVpcEncryptionControlResult = {}  # type: ignore[typeddict-item]
    child_vpc_encryption_control = el.find("vpcEncryptionControl")
    if child_vpc_encryption_control is not None:
        import capo_ec2.types.vpc_encryption_control

        out["vpc_encryption_control"] = (
            capo_ec2.types.vpc_encryption_control._deserialize_ec2_query(
                child_vpc_encryption_control
            )
        )
    return out
