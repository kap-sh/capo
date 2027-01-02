"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityTemplateDeletionStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

"""<p>Contains the status of a workload identity template deletion, returned as <code>Status</code> by the <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityTemplate.html">DeleteWorkloadIdentityTemplate</a> operation.</p> <p>The deletion is synchronous, so <code>SUCCEEDED</code> is the only value a response can carry.</p>"""
WorkloadIdentityTemplateDeletionStatusType: TypeAlias = Literal["SUCCEEDED",]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> WorkloadIdentityTemplateDeletionStatusType:
    return cast(WorkloadIdentityTemplateDeletionStatusType, text)


def _deserialize_query(el: Element) -> WorkloadIdentityTemplateDeletionStatusType:
    return _from_query_text(el.text or "")
