"""Generated from Smithy shape ``com.amazonaws.macie2#GetMemberResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.relationship_status
    import capo_macie2.types.tag_map


class GetMemberResponse(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services account ID for the account.</p>"""
    administrator_account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services account ID for the administrator account.</p>"""
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the account.</p>"""
    email: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The email address for the account. This value is null if the account is associated with the administrator account through Organizations.</p>"""
    invited_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when an Amazon Macie membership invitation was last sent to the account. This value is null if a Macie membership invitation hasn't been sent to the account.</p>"""
    master_account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>(Deprecated) The Amazon Web Services account ID for the administrator account. This property has been replaced by the administratorAccountId property and is retained only for backward compatibility.</p>"""
    relationship_status: NotRequired[
        "capo_macie2.types.relationship_status.RelationshipStatus"
    ]
    """<p>The current status of the relationship between the account and the administrator account.</p>"""
    tags: NotRequired["capo_macie2.types.tag_map.TagMap"]
    """<p>A map of key-value pairs that specifies which tags (keys and values) are associated with the account in Amazon Macie.</p>"""
    updated_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, of the most recent change to the status of the relationship between the account and the administrator account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMemberResponse:
    out: GetMemberResponse = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("administratorAccountId") is not None:
        out["administrator_account_id"] = data["administratorAccountId"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("email") is not None:
        out["email"] = data["email"]
    if data.get("invitedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["invited_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["invitedAt"]
        )
    if data.get("masterAccountId") is not None:
        out["master_account_id"] = data["masterAccountId"]
    if data.get("relationshipStatus") is not None:
        import capo_macie2.types.relationship_status

        out["relationship_status"] = (
            capo_macie2.types.relationship_status._deserialize_json(
                data["relationshipStatus"]
            )
        )
    if data.get("tags") is not None:
        import capo_macie2.types.tag_map

        out["tags"] = capo_macie2.types.tag_map._deserialize_json(data["tags"])
    if data.get("updatedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["updated_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["updatedAt"]
        )
    return out
