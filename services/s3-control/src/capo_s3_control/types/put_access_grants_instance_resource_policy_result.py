"""Generated from Smithy shape ``com.amazonaws.s3control#PutAccessGrantsInstanceResourcePolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.creation_timestamp
    import capo_s3_control.types.organization
    import capo_s3_control.types.policy_document


class PutAccessGrantsInstanceResourcePolicyResult(TypedDict, closed=True):
    policy: NotRequired["capo_s3_control.types.policy_document.PolicyDocument"]
    """<p>The updated resource policy of the S3 Access Grants instance.</p>"""
    organization: NotRequired["capo_s3_control.types.organization.Organization"]
    """<p>The Organization of the resource policy of the S3 Access Grants instance.</p>"""
    created_at: NotRequired[
        "capo_s3_control.types.creation_timestamp.CreationTimestamp"
    ]
    """<p>The date and time when you created the S3 Access Grants instance resource policy. </p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> PutAccessGrantsInstanceResourcePolicyResult:
    out: PutAccessGrantsInstanceResourcePolicyResult = {}  # type: ignore[typeddict-item]
    child_policy = el.find("Policy")
    if child_policy is not None:
        out["policy"] = str(child_policy.text or "")
    child_organization = el.find("Organization")
    if child_organization is not None:
        out["organization"] = str(child_organization.text or "")
    child_created_at = el.find("CreatedAt")
    if child_created_at is not None:
        import capo_s3_control.types.creation_timestamp

        out["created_at"] = capo_s3_control.types.creation_timestamp._deserialize_xml(
            child_created_at
        )
    return out
