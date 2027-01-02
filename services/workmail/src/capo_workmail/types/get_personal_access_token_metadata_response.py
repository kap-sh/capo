"""Generated from Smithy shape ``com.amazonaws.workmail#GetPersonalAccessTokenMetadataResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.personal_access_token_id
    import capo_workmail.types.personal_access_token_name
    import capo_workmail.types.personal_access_token_scope_list
    import capo_workmail.types.timestamp
    import capo_workmail.types.work_mail_identifier


class GetPersonalAccessTokenMetadataResponse(TypedDict, closed=True):
    personal_access_token_id: NotRequired[
        "capo_workmail.types.personal_access_token_id.PersonalAccessTokenId"
    ]
    """<p> The Personal Access Token ID.</p>"""
    user_id: NotRequired["capo_workmail.types.work_mail_identifier.WorkMailIdentifier"]
    """<p> The WorkMail User ID. </p>"""
    name: NotRequired[
        "capo_workmail.types.personal_access_token_name.PersonalAccessTokenName"
    ]
    """<p> The Personal Access Token name. </p>"""
    date_created: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p> The date when the Personal Access Token ID was created. </p>"""
    date_last_used: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p> The date when the Personal Access Token ID was last used. </p>"""
    expires_time: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p> The time when the Personal Access Token ID will expire. </p>"""
    scopes: NotRequired[
        "capo_workmail.types.personal_access_token_scope_list.PersonalAccessTokenScopeList"
    ]
    """<p> Lists all the Personal Access Token permissions for a mailbox. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPersonalAccessTokenMetadataResponse:
    out: GetPersonalAccessTokenMetadataResponse = {}  # type: ignore[typeddict-item]
    if data.get("PersonalAccessTokenId") is not None:
        out["personal_access_token_id"] = data["PersonalAccessTokenId"]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("DateCreated") is not None:
        import capo_workmail.types.timestamp

        out["date_created"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateCreated"]
        )
    if data.get("DateLastUsed") is not None:
        import capo_workmail.types.timestamp

        out["date_last_used"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateLastUsed"]
        )
    if data.get("ExpiresTime") is not None:
        import capo_workmail.types.timestamp

        out["expires_time"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["ExpiresTime"]
        )
    if data.get("Scopes") is not None:
        import capo_workmail.types.personal_access_token_scope_list

        out["scopes"] = (
            capo_workmail.types.personal_access_token_scope_list._deserialize_aws_json_1_1(
                data["Scopes"]
            )
        )
    return out
