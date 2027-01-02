"""Generated from Smithy shape ``com.amazonaws.chime#Account``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.account_status
    import capo_chime.types.account_type
    import capo_chime.types.iso8601_timestamp
    import capo_chime.types.license
    import capo_chime.types.license_list
    import capo_chime.types.signin_delegate_group_list
    import capo_chime.types.string


class Account(TypedDict, closed=True):
    aws_account_id: "capo_chime.types.string.String"
    """<p>The AWS account ID.</p>"""
    account_id: "capo_chime.types.string.String"
    """<p>The Amazon Chime account ID.</p>"""
    name: "capo_chime.types.string.String"
    """<p>The Amazon Chime account name.</p>"""
    account_type: NotRequired["capo_chime.types.account_type.AccountType"]
    """<p>The Amazon Chime account type. For more information about different account types, see <a href="https://docs.aws.amazon.com/chime/latest/ag/manage-chime-account.html">Managing Your Amazon Chime Accounts</a> in the <i>Amazon Chime Administration Guide</i>.</p>"""
    created_timestamp: NotRequired[
        "capo_chime.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The Amazon Chime account creation timestamp, in ISO 8601 format.</p>"""
    default_license: NotRequired["capo_chime.types.license.License"]
    """<p>The default license for the Amazon Chime account.</p>"""
    supported_licenses: NotRequired["capo_chime.types.license_list.LicenseList"]
    """<p>Supported licenses for the Amazon Chime account.</p>"""
    account_status: NotRequired["capo_chime.types.account_status.AccountStatus"]
    """<p>The status of the account.</p>"""
    signin_delegate_groups: NotRequired[
        "capo_chime.types.signin_delegate_group_list.SigninDelegateGroupList"
    ]
    """<p>The sign-in delegate groups associated with the account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Account:
    out: Account = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("AccountType") is not None:
        import capo_chime.types.account_type

        out["account_type"] = capo_chime.types.account_type._deserialize_json(
            data["AccountType"]
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_chime.types.iso8601_timestamp

        out["created_timestamp"] = capo_chime.types.iso8601_timestamp._deserialize_json(
            data["CreatedTimestamp"]
        )
    if data.get("DefaultLicense") is not None:
        import capo_chime.types.license

        out["default_license"] = capo_chime.types.license._deserialize_json(
            data["DefaultLicense"]
        )
    if data.get("SupportedLicenses") is not None:
        import capo_chime.types.license_list

        out["supported_licenses"] = capo_chime.types.license_list._deserialize_json(
            data["SupportedLicenses"]
        )
    if data.get("AccountStatus") is not None:
        import capo_chime.types.account_status

        out["account_status"] = capo_chime.types.account_status._deserialize_json(
            data["AccountStatus"]
        )
    if data.get("SigninDelegateGroups") is not None:
        import capo_chime.types.signin_delegate_group_list

        out["signin_delegate_groups"] = (
            capo_chime.types.signin_delegate_group_list._deserialize_json(
                data["SigninDelegateGroups"]
            )
        )
    return out
