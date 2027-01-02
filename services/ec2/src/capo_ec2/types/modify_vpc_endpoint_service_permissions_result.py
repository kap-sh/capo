"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVpcEndpointServicePermissionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.added_principal_set
    import capo_ec2.types.boolean


class ModifyVpcEndpointServicePermissionsResult(TypedDict, closed=True):
    added_principals: NotRequired[
        "capo_ec2.types.added_principal_set.AddedPrincipalSet"
    ]
    """<p>Information about the added principals.</p>"""
    return_value: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Returns <code>true</code> if the request succeeds; otherwise, it returns an error.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyVpcEndpointServicePermissionsResult:
    out: ModifyVpcEndpointServicePermissionsResult = {}  # type: ignore[typeddict-item]
    child_added_principals = el.find("addedPrincipalSet")
    if child_added_principals is not None:
        import capo_ec2.types.added_principal_set

        out["added_principals"] = (
            capo_ec2.types.added_principal_set._deserialize_ec2_query(
                child_added_principals
            )
        )
    child_return_value = el.find("return")
    if child_return_value is not None:
        out["return_value"] = (child_return_value.text or "").lower() == "true"
    return out
