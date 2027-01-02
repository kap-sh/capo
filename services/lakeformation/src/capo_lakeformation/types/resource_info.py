"""Generated from Smithy shape ``com.amazonaws.lakeformation#ResourceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.account_id_string
    import capo_lakeformation.types.iam_role_arn
    import capo_lakeformation.types.last_modified_timestamp
    import capo_lakeformation.types.nullable_boolean
    import capo_lakeformation.types.resource_arn_string
    import capo_lakeformation.types.verification_status


class ResourceInfo(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_lakeformation.types.resource_arn_string.ResourceArnString"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    role_arn: NotRequired["capo_lakeformation.types.iam_role_arn.IAMRoleArn"]
    """<p>The IAM role that registered a resource.</p>"""
    last_modified: NotRequired[
        "capo_lakeformation.types.last_modified_timestamp.LastModifiedTimestamp"
    ]
    """<p>The date and time the resource was last modified.</p>"""
    with_federation: NotRequired[
        "capo_lakeformation.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Whether or not the resource is a federated resource.</p>"""
    hybrid_access_enabled: NotRequired[
        "capo_lakeformation.types.nullable_boolean.NullableBoolean"
    ]
    """<p> Indicates whether the data access of tables pointing to the location can be managed by both Lake Formation permissions as well as Amazon S3 bucket policies. </p>"""
    with_privileged_access: NotRequired[
        "capo_lakeformation.types.nullable_boolean.NullableBoolean"
    ]
    """<p>Grants the calling principal the permissions to perform all supported Lake Formation operations on the registered data location. </p>"""
    verification_status: NotRequired[
        "capo_lakeformation.types.verification_status.VerificationStatus"
    ]
    """<p>Indicates whether the registered role has sufficient permissions to access registered Amazon S3 location. Verification Status can be one of the following: </p> <ul> <li> <p>VERIFIED - Registered role has sufficient permissions to access registered Amazon S3 location.</p> </li> <li> <p>NOT_VERIFIED - Registered role does not have sufficient permissions to access registered Amazon S3 location.</p> </li> <li> <p>VERIFICATION_FAILED - Unable to verify if the registered role can access the registered Amazon S3 location.</p> </li> </ul>"""
    expected_resource_owner_account: NotRequired[
        "capo_lakeformation.types.account_id_string.AccountIdString"
    ]
    """<p>The Amazon Web Services account that owns the Glue tables associated with specific Amazon S3 locations. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceInfo:
    out: ResourceInfo = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("LastModified") is not None:
        import capo_lakeformation.types.last_modified_timestamp

        out["last_modified"] = (
            capo_lakeformation.types.last_modified_timestamp._deserialize_json(
                data["LastModified"]
            )
        )
    if data.get("WithFederation") is not None:
        out["with_federation"] = data["WithFederation"]
    if data.get("HybridAccessEnabled") is not None:
        out["hybrid_access_enabled"] = data["HybridAccessEnabled"]
    if data.get("WithPrivilegedAccess") is not None:
        out["with_privileged_access"] = data["WithPrivilegedAccess"]
    if data.get("VerificationStatus") is not None:
        import capo_lakeformation.types.verification_status

        out["verification_status"] = (
            capo_lakeformation.types.verification_status._deserialize_json(
                data["VerificationStatus"]
            )
        )
    if data.get("ExpectedResourceOwnerAccount") is not None:
        out["expected_resource_owner_account"] = data["ExpectedResourceOwnerAccount"]
    return out
