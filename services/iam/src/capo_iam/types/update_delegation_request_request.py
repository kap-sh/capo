"""Generated from Smithy shape ``com.amazonaws.iam#UpdateDelegationRequestRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.delegation_request_id_type
    import capo_iam.types.notes_type


class UpdateDelegationRequestRequest(TypedDict, closed=True):
    delegation_request_id: (
        "capo_iam.types.delegation_request_id_type.delegationRequestIdType"
    )
    """<p>The unique identifier of the delegation request to update.</p>"""
    notes: NotRequired["capo_iam.types.notes_type.notesType"]
    """<p>Additional notes or comments to add to the delegation request.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateDelegationRequestRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}DelegationRequestId", str(value["delegation_request_id"]))
    )
    if "notes" in value:
        pairs.append((f"{key_prefix}Notes", str(value["notes"])))
