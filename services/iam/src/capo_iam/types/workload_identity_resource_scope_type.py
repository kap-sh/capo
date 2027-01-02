"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityResourceScopeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

"""<p>Contains the scope a workload identity or a workload identity template is created at. <code>ACCOUNT</code> is your account and <code>ORGANIZATION</code> is your organization.</p>"""
WorkloadIdentityResourceScopeType: TypeAlias = Literal[
    "ACCOUNT",
    "ORGANIZATION",
]


# --- awsQuery ser/de ---
def _to_query_text(value: WorkloadIdentityResourceScopeType) -> str:
    return value


def _from_query_text(text: str) -> WorkloadIdentityResourceScopeType:
    return cast(WorkloadIdentityResourceScopeType, text)


def _serialize_query(
    value: WorkloadIdentityResourceScopeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> WorkloadIdentityResourceScopeType:
    return _from_query_text(el.text or "")
