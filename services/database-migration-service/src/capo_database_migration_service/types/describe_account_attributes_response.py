"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#DescribeAccountAttributesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.account_quota_list
    import capo_database_migration_service.types.string


class DescribeAccountAttributesResponse(TypedDict, closed=True):
    account_quotas: NotRequired[
        "capo_database_migration_service.types.account_quota_list.AccountQuotaList"
    ]
    """<p>Account quota information.</p>"""
    unique_account_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>A unique DMS identifier for an account in a particular Amazon Web Services Region. The value of this identifier has the following format: <code>c99999999999</code>. DMS uses this identifier to name artifacts. For example, DMS uses this identifier to name the default Amazon S3 bucket for storing task assessment reports in a given Amazon Web Services Region. The format of this S3 bucket name is the following: <code>dms-<i>AccountNumber</i>-<i>UniqueAccountIdentifier</i>.</code> Here is an example name for this default S3 bucket: <code>dms-111122223333-c44445555666</code>.</p> <note> <p>DMS supports the <code>UniqueAccountIdentifier</code> parameter in versions 3.1.4 and later.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAccountAttributesResponse:
    out: DescribeAccountAttributesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccountQuotas") is not None:
        import capo_database_migration_service.types.account_quota_list

        out["account_quotas"] = (
            capo_database_migration_service.types.account_quota_list._deserialize_aws_json_1_1(
                data["AccountQuotas"]
            )
        )
    if data.get("UniqueAccountIdentifier") is not None:
        out["unique_account_identifier"] = data["UniqueAccountIdentifier"]
    return out
