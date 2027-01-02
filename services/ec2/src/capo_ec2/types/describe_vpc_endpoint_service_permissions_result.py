"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVpcEndpointServicePermissionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.allowed_principal_set
    import capo_ec2.types.string


class DescribeVpcEndpointServicePermissionsResult(TypedDict, closed=True):
    allowed_principals: NotRequired[
        "capo_ec2.types.allowed_principal_set.AllowedPrincipalSet"
    ]
    """<p>Information about the allowed principals.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVpcEndpointServicePermissionsResult:
    out: DescribeVpcEndpointServicePermissionsResult = {}  # type: ignore[typeddict-item]
    child_allowed_principals = el.find("allowedPrincipals")
    if child_allowed_principals is not None:
        import capo_ec2.types.allowed_principal_set

        out["allowed_principals"] = (
            capo_ec2.types.allowed_principal_set._deserialize_ec2_query(
                child_allowed_principals
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
