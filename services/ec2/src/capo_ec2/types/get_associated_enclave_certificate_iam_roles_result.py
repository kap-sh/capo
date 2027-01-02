"""Generated from Smithy shape ``com.amazonaws.ec2#GetAssociatedEnclaveCertificateIamRolesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.associated_roles_list


class GetAssociatedEnclaveCertificateIamRolesResult(TypedDict, closed=True):
    associated_roles: NotRequired[
        "capo_ec2.types.associated_roles_list.AssociatedRolesList"
    ]
    """<p>Information about the associated IAM roles.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> GetAssociatedEnclaveCertificateIamRolesResult:
    out: GetAssociatedEnclaveCertificateIamRolesResult = {}  # type: ignore[typeddict-item]
    child_associated_roles = el.find("associatedRoleSet")
    if child_associated_roles is not None:
        import capo_ec2.types.associated_roles_list

        out["associated_roles"] = (
            capo_ec2.types.associated_roles_list._deserialize_ec2_query(
                child_associated_roles
            )
        )
    return out
