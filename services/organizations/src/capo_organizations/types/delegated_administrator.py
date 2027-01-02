"""Generated from Smithy shape ``com.amazonaws.organizations#DelegatedAdministrator``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.account_arn
    import capo_organizations.types.account_id
    import capo_organizations.types.account_joined_method
    import capo_organizations.types.account_name
    import capo_organizations.types.account_state
    import capo_organizations.types.account_status
    import capo_organizations.types.email
    import capo_organizations.types.timestamp


class DelegatedAdministrator(TypedDict, closed=True):
    id: NotRequired["capo_organizations.types.account_id.AccountId"]
    """<p>The unique identifier (ID) of the delegated administrator's account.</p>"""
    arn: NotRequired["capo_organizations.types.account_arn.AccountArn"]
    """<p>The Amazon Resource Name (ARN) of the delegated administrator's account.</p>"""
    email: NotRequired["capo_organizations.types.email.Email"]
    """<p>The email address that is associated with the delegated administrator's Amazon Web Services account.</p>"""
    name: NotRequired["capo_organizations.types.account_name.AccountName"]
    """<p>The friendly name of the delegated administrator's account.</p>"""
    status: NotRequired["capo_organizations.types.account_status.AccountStatus"]
    """<p>The status of the delegated administrator's account in the organization.</p>"""
    state: NotRequired["capo_organizations.types.account_state.AccountState"]
    """<p>Each state represents a specific phase in the account lifecycle. Use this information to manage account access, automate workflows, or trigger actions based on account state changes.</p> <p>For more information about account states and their implications, see <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_accounts_account_state.html">Monitor the state of your Amazon Web Services accounts </a> in the <i>Organizations User Guide</i>.</p>"""
    joined_method: NotRequired[
        "capo_organizations.types.account_joined_method.AccountJoinedMethod"
    ]
    """<p>The method by which the delegated administrator's account joined the organization.</p>"""
    joined_timestamp: NotRequired["capo_organizations.types.timestamp.Timestamp"]
    """<p>The date when the delegated administrator's account became a part of the organization.</p>"""
    delegation_enabled_date: NotRequired["capo_organizations.types.timestamp.Timestamp"]
    """<p>The date when the account was made a delegated administrator.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DelegatedAdministrator:
    out: DelegatedAdministrator = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Email") is not None:
        out["email"] = data["Email"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_organizations.types.account_status

        out["status"] = (
            capo_organizations.types.account_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("State") is not None:
        import capo_organizations.types.account_state

        out["state"] = capo_organizations.types.account_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("JoinedMethod") is not None:
        import capo_organizations.types.account_joined_method

        out["joined_method"] = (
            capo_organizations.types.account_joined_method._deserialize_aws_json_1_1(
                data["JoinedMethod"]
            )
        )
    if data.get("JoinedTimestamp") is not None:
        import capo_organizations.types.timestamp

        out["joined_timestamp"] = (
            capo_organizations.types.timestamp._deserialize_aws_json_1_1(
                data["JoinedTimestamp"]
            )
        )
    if data.get("DelegationEnabledDate") is not None:
        import capo_organizations.types.timestamp

        out["delegation_enabled_date"] = (
            capo_organizations.types.timestamp._deserialize_aws_json_1_1(
                data["DelegationEnabledDate"]
            )
        )
    return out


def _redact_sensitive(value: DelegatedAdministrator) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "email" in value:
        out["email"] = "*** Sensitive Data Redacted ***"
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out
