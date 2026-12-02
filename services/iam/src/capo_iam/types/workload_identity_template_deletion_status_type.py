"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityTemplateDeletionStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

"""<p>Contains the status of a workload identity template deletion, returned as <code>Status</code> by the <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteWorkloadIdentityTemplate.html">DeleteWorkloadIdentityTemplate</a> operation.</p> <p>The deletion is synchronous, so <code>SUCCEEDED</code> is the only value a response can carry.</p>"""
WorkloadIdentityTemplateDeletionStatusType: TypeAlias = Literal["SUCCEEDED",]


# --- awsQuery ser/de ---
def to_query_text(value: WorkloadIdentityTemplateDeletionStatusType) -> str:
    return value


def from_query_text(text: str) -> WorkloadIdentityTemplateDeletionStatusType:
    return cast(WorkloadIdentityTemplateDeletionStatusType, text)


def serialize_query(
    value: WorkloadIdentityTemplateDeletionStatusType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> WorkloadIdentityTemplateDeletionStatusType:
    return from_query_text(el.text or "")
