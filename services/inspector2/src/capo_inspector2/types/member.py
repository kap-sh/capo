"""Generated from Smithy shape ``com.amazonaws.inspector2#Member``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id
    import capo_inspector2.types.date_time_timestamp
    import capo_inspector2.types.relationship_status


class Member(TypedDict, closed=True):
    account_id: NotRequired["capo_inspector2.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the member account.</p>"""
    relationship_status: NotRequired[
        "capo_inspector2.types.relationship_status.RelationshipStatus"
    ]
    """<p>The status of the member account.</p>"""
    delegated_admin_account_id: NotRequired[
        "capo_inspector2.types.account_id.AccountId"
    ]
    """<p>The Amazon Web Services account ID of the Amazon Inspector delegated administrator for this member account.</p>"""
    updated_at: NotRequired[
        "capo_inspector2.types.date_time_timestamp.DateTimeTimestamp"
    ]
    """<p>A timestamp showing when the status of this member was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Member:
    out: Member = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("relationshipStatus") is not None:
        out["relationship_status"] = data["relationshipStatus"]
    if data.get("delegatedAdminAccountId") is not None:
        out["delegated_admin_account_id"] = data["delegatedAdminAccountId"]
    if data.get("updatedAt") is not None:
        import capo_inspector2.types.date_time_timestamp

        out["updated_at"] = capo_inspector2.types.date_time_timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
