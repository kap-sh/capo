"""Generated from Smithy shape ``com.amazonaws.s3control#ListAccessGrantsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.account_id
    import capo_s3_control.types.continuation_token
    import capo_s3_control.types.grantee_identifier
    import capo_s3_control.types.grantee_type
    import capo_s3_control.types.identity_center_application_arn
    import capo_s3_control.types.max_results
    import capo_s3_control.types.permission
    import capo_s3_control.types.s3_prefix


class ListAccessGrantsRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p>The Amazon Web Services account ID of the S3 Access Grants instance.</p>"""
    next_token: NotRequired[
        "capo_s3_control.types.continuation_token.ContinuationToken"
    ]
    """<p>A pagination token to request the next page of results. Pass this value into a subsequent <code>List Access Grants</code> request in order to retrieve the next page of results.</p>"""
    max_results: NotRequired["capo_s3_control.types.max_results.MaxResults"]
    """<p>The maximum number of access grants that you would like returned in the <code>List Access Grants</code> response. If the results include the pagination token <code>NextToken</code>, make another call using the <code>NextToken</code> to determine if there are more results.</p>"""
    grantee_type: NotRequired["capo_s3_control.types.grantee_type.GranteeType"]
    """<p>The type of the grantee to which access has been granted. It can be one of the following values:</p> <ul> <li> <p> <code>IAM</code> - An IAM user or role.</p> </li> <li> <p> <code>DIRECTORY_USER</code> - A user from your corporate directory. The user can sign in through IAM Identity Center or through IAM federation with your external identity provider.</p> </li> <li> <p> <code>DIRECTORY_GROUP</code> - A group from your corporate directory. Group grants match users who sign in through IAM Identity Center. They also match users who sign in through IAM federation when the IAM identity provider is configured for <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html">group-based access</a>.</p> </li> <li> <p> <code>ATTRIBUTE</code> - A runtime claim that you map on your IAM identity provider, such as a department. The grant matches every user who signs in through IAM federation with this runtime claim and value.</p> </li> </ul>"""
    grantee_identifier: NotRequired[
        "capo_s3_control.types.grantee_identifier.GranteeIdentifier"
    ]
    """<p>The unique identifier of the <code>Grantee</code>. The format depends on the grantee type:</p> <ul> <li> <p> <code>IAM</code> - The IAM Amazon Resource Name (ARN) of the user or role.</p> </li> <li> <p> <code>DIRECTORY_USER</code> - The user's name, or the ID that IAM Identity Center uses for the user, for example, <code>a1b2c3d4-5678-90ab-cdef-EXAMPLE11111</code>. For IAM federation, the name is the subject that IAM sets from your identity provider token, for example, the user ID <code>00u1a2b3c4EXAMPLE</code>. For IAM Identity Center, the name is the user's username.</p> </li> <li> <p> <code>DIRECTORY_GROUP</code> - The group's display name in IAM Identity Center, for example, <code>finance-analysts</code>, or the group's IAM Identity Center ID.</p> </li> <li> <p> <code>ATTRIBUTE</code> - One runtime claim and its value, in the form <code>aws:TransactionContext/IdentityProvider/<i>key</i>=<i>value</i> </code>, for example, <code>aws:TransactionContext/IdentityProvider/department=Finance</code>. Each attribute grant contains one key and one value.</p> </li> </ul> <p>S3 Access Grants stores the identifier exactly as you enter it. It compares identifiers exactly, and the comparison is case sensitive. S3 Access Grants doesn't check that the user, group, or attribute exists when you create the grant.</p> <p>User names can be up to 128 characters long. They can contain letters, numbers, spaces, and the characters <code>_ . : / = + - @</code>. Group names can be up to 128 characters long. They can contain any character that IAM Identity Center allows in a group display name, such as <code>R&D</code> or <code>Finance (EU)</code>. Attribute keys and values can each be up to 128 characters long. Both can contain letters, numbers, and the characters <code>_ . : / + - @</code>. Values can also contain spaces and <code>=</code>. As a best practice, use an immutable user ID from your identity provider instead of an email address.</p> <p>The filter matches the identifier stored in the grant. A grant for a user's name and a grant for the same user's IAM Identity Center user ID are separate grants.</p>"""
    permission: NotRequired["capo_s3_control.types.permission.Permission"]
    """<p>The type of permission granted to your S3 data, which can be set to one of the following values:</p> <ul> <li> <p> <code>READ</code> – Grant read-only access to the S3 data.</p> </li> <li> <p> <code>WRITE</code> – Grant write-only access to the S3 data.</p> </li> <li> <p> <code>READWRITE</code> – Grant both read and write access to the S3 data.</p> </li> </ul>"""
    grant_scope: NotRequired["capo_s3_control.types.s3_prefix.S3Prefix"]
    """<p>The S3 path of the data to which you are granting access. It is the result of appending the <code>Subprefix</code> to the location scope.</p>"""
    application_arn: NotRequired[
        "capo_s3_control.types.identity_center_application_arn.IdentityCenterApplicationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of an Amazon Web Services IAM Identity Center application associated with your Identity Center instance. If the grant includes an application ARN, the grantee can only access the S3 data through this application. </p> <p>Grants with an application ARN match only users who sign in through an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation.</p>"""


# --- restXml ser/de ---
def serialize_xml(value: ListAccessGrantsRequest, parent: Element, tag: str) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> ListAccessGrantsRequest:
    out: ListAccessGrantsRequest = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_max_results = el.find("MaxResults")
    if child_max_results is not None:
        out["max_results"] = int(child_max_results.text or "")
    child_grantee_type = el.find("GranteeType")
    if child_grantee_type is not None:
        import capo_s3_control.types.grantee_type

        out["grantee_type"] = capo_s3_control.types.grantee_type.deserialize_xml(
            child_grantee_type
        )
    child_grantee_identifier = el.find("GranteeIdentifier")
    if child_grantee_identifier is not None:
        out["grantee_identifier"] = str(child_grantee_identifier.text or "")
    child_permission = el.find("Permission")
    if child_permission is not None:
        import capo_s3_control.types.permission

        out["permission"] = capo_s3_control.types.permission.deserialize_xml(
            child_permission
        )
    child_grant_scope = el.find("GrantScope")
    if child_grant_scope is not None:
        out["grant_scope"] = str(child_grant_scope.text or "")
    child_application_arn = el.find("ApplicationArn")
    if child_application_arn is not None:
        out["application_arn"] = str(child_application_arn.text or "")
    return out
