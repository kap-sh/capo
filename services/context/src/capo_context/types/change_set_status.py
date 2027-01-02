"""Generated from Smithy shape ``com.amazonaws.context#ChangeSetStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle status of a change set. Valid values:</p> <ul> <li> <p> <code>DRAFT</code> - AWS Context is evaluating the change set against the agent context's curation policies. It moves to <code>SUPPRESSED</code> if a policy denies it, to <code>PENDING</code> if a policy holds it for review, or to <code>AUTHORIZED</code> if the policies permit it.</p> </li> <li> <p> <code>PENDING</code> - Held for review as a curation proposal. It moves to <code>AUTHORIZED</code> or <code>SUPPRESSED</code> when the proposal is decided, or to <code>FAILED</code> if applying the accepted change set fails. While the change set is <code>PENDING</code>, you can remove operations from it with <code>UpdateChangeSet</code>.</p> </li> <li> <p> <code>AUTHORIZED</code> - The change set is approved, and AWS Context is applying it. It moves to <code>PUBLISHED</code> or <code>FAILED</code>, or back to <code>PENDING</code> if it must be reviewed again.</p> </li> <li> <p> <code>SUPPRESSED</code> - AWS Context won't apply the change set. This status is final.</p> </li> <li> <p> <code>PUBLISHED</code> - AWS Context applied the change set. This status is final.</p> </li> <li> <p> <code>FAILED</code> - AWS Context couldn't apply the change set. If AWS Context retries the apply, the status can change to <code>PUBLISHED</code> or <code>PENDING</code>.</p> </li> </ul> <p> <code>changeSetVersion</code> increases on each edit and each status change.</p>"""
ChangeSetStatus: TypeAlias = Literal[
    "DRAFT",
    "PENDING",
    "AUTHORIZED",
    "SUPPRESSED",
    "PUBLISHED",
    "FAILED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ChangeSetStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> ChangeSetStatus:
    return cast(ChangeSetStatus, data)
