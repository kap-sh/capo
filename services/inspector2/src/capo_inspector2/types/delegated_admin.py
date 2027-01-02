"""Generated from Smithy shape ``com.amazonaws.inspector2#DelegatedAdmin``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.account_id
    import capo_inspector2.types.relationship_status


class DelegatedAdmin(TypedDict, closed=True):
    account_id: NotRequired["capo_inspector2.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID of the Amazon Inspector delegated administrator for your organization.</p>"""
    relationship_status: NotRequired[
        "capo_inspector2.types.relationship_status.RelationshipStatus"
    ]
    """<p>The status of the Amazon Inspector delegated administrator.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DelegatedAdmin:
    out: DelegatedAdmin = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("relationshipStatus") is not None:
        out["relationship_status"] = data["relationshipStatus"]
    return out
