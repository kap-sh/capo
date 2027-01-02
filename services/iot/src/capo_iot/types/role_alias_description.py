"""Generated from Smithy shape ``com.amazonaws.iot#RoleAliasDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.aws_account_id
    import capo_iot.types.credential_duration_seconds
    import capo_iot.types.date_type
    import capo_iot.types.role_alias
    import capo_iot.types.role_alias_arn
    import capo_iot.types.role_arn


class RoleAliasDescription(TypedDict, closed=True):
    role_alias: NotRequired["capo_iot.types.role_alias.RoleAlias"]
    """<p>The role alias.</p>"""
    role_alias_arn: NotRequired["capo_iot.types.role_alias_arn.RoleAliasArn"]
    """<p>The ARN of the role alias.</p>"""
    role_arn: NotRequired["capo_iot.types.role_arn.RoleArn"]
    """<p>The role ARN.</p>"""
    owner: NotRequired["capo_iot.types.aws_account_id.AwsAccountId"]
    """<p>The role alias owner.</p>"""
    credential_duration_seconds: NotRequired[
        "capo_iot.types.credential_duration_seconds.CredentialDurationSeconds"
    ]
    """<p>The number of seconds for which the credential is valid.</p>"""
    creation_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The UNIX timestamp of when the role alias was created.</p>"""
    last_modified_date: NotRequired["capo_iot.types.date_type.DateType"]
    """<p>The UNIX timestamp of when the role alias was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoleAliasDescription:
    out: RoleAliasDescription = {}  # type: ignore[typeddict-item]
    if data.get("roleAlias") is not None:
        out["role_alias"] = data["roleAlias"]
    if data.get("roleAliasArn") is not None:
        out["role_alias_arn"] = data["roleAliasArn"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("owner") is not None:
        out["owner"] = data["owner"]
    if data.get("credentialDurationSeconds") is not None:
        out["credential_duration_seconds"] = data["credentialDurationSeconds"]
    if data.get("creationDate") is not None:
        import capo_iot.types.date_type

        out["creation_date"] = capo_iot.types.date_type._deserialize_json(
            data["creationDate"]
        )
    if data.get("lastModifiedDate") is not None:
        import capo_iot.types.date_type

        out["last_modified_date"] = capo_iot.types.date_type._deserialize_json(
            data["lastModifiedDate"]
        )
    return out
