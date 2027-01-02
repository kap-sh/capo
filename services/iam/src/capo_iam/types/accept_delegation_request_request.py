"""Generated from Smithy shape ``com.amazonaws.iam#AcceptDelegationRequestRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.delegation_request_id_type


class AcceptDelegationRequestRequest(TypedDict, closed=True):
    delegation_request_id: (
        "capo_iam.types.delegation_request_id_type.delegationRequestIdType"
    )
    """<p>The unique identifier of the delegation request to accept.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AcceptDelegationRequestRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (f"{key_prefix}DelegationRequestId", str(value["delegation_request_id"]))
    )
