"""Generated from Smithy shape ``com.amazonaws.macie2#Invitation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.relationship_status


class Invitation(TypedDict, closed=True):
    account_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The Amazon Web Services account ID for the account that sent the invitation.</p>"""
    invitation_id: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the invitation.</p>"""
    invited_at: NotRequired["capo_macie2.types.__timestamp_iso8601.__timestampIso8601"]
    """<p>The date and time, in UTC and extended ISO 8601 format, when the invitation was sent.</p>"""
    relationship_status: NotRequired[
        "capo_macie2.types.relationship_status.RelationshipStatus"
    ]
    """<p>The status of the relationship between the account that sent the invitation and the account that received the invitation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Invitation:
    out: Invitation = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("invitationId") is not None:
        out["invitation_id"] = data["invitationId"]
    if data.get("invitedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["invited_at"] = capo_macie2.types.__timestamp_iso8601._deserialize_json(
            data["invitedAt"]
        )
    if data.get("relationshipStatus") is not None:
        import capo_macie2.types.relationship_status

        out["relationship_status"] = (
            capo_macie2.types.relationship_status._deserialize_json(
                data["relationshipStatus"]
            )
        )
    return out
