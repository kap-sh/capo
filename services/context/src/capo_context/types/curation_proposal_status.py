"""Generated from Smithy shape ``com.amazonaws.context#CurationProposalStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The review status of a curation proposal. Valid values:</p> <ul> <li> <p> <code>PENDING_REVIEW</code> - Waiting for a curator's decision. This is the initial status, and the only status that AcceptCurationProposal and RejectCurationProposal act on.</p> </li> <li> <p> <code>APPROVED</code> - A curator accepted the proposal. Its change set is published or publishing.</p> </li> <li> <p> <code>REJECTED</code> - The proposal was closed without applying its change set. A curator rejected it, or AWS Context rejected it when the review window of a policy that held it passed with no decision (<code>statusReasonCode</code> <code>REQUEST_EXPIRED</code>). This status is final.</p> </li> <li> <p> <code>SUPERSEDED</code> - A newer proposal for the same document replaced this one. This status is final.</p> </li> <li> <p> <code>PUBLISHING</code> - The proposal was accepted, and AWS Context is publishing a change set that loads an ontology schema asynchronously. The status then changes to <code>APPROVED</code> or <code>FAILED</code>. A change set from an <code>IMPORT_ONTOLOGY</code> task publishes synchronously when accepted, so its proposal never has this status.</p> </li> <li> <p> <code>FAILED</code> - The proposal was accepted, but publishing its change set failed. This status is final. To apply the change, submit it again.</p> </li> <li> <p> <code>ARCHIVED</code> - The connection that produced the proposal was removed from the agent context, and <code>statusReason.code</code> is <code>CONNECTION_REMOVED</code>. AWS Context moves a proposal from <code>PENDING_REVIEW</code> to <code>ARCHIVED</code> without any curator action. This status is final.</p> </li> </ul> <p>Accepting or rejecting a proposal that isn't <code>PENDING_REVIEW</code> fails with <code>ConflictException</code>, unless it's a retry with the same <code>clientToken</code>. AWS Context can add values to this set, so handle a status that you don't recognize.</p>"""
CurationProposalStatus: TypeAlias = Literal[
    "PENDING_REVIEW",
    "APPROVED",
    "REJECTED",
    "SUPERSEDED",
    "FAILED",
    "PUBLISHING",
    "ARCHIVED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CurationProposalStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> CurationProposalStatus:
    return cast(CurationProposalStatus, data)
