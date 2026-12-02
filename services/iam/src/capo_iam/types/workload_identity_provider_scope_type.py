"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityProviderScopeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

"""<p>Contains the scope a workload identity provider is created at, which is fixed at creation. <code>ACCOUNT</code> is your account and <code>ORGANIZATION</code> is your organization.</p>"""
workloadIdentityProviderScopeType: TypeAlias = Literal[
    "ACCOUNT",
    "ORGANIZATION",
]


# --- awsQuery ser/de ---
def to_query_text(value: workloadIdentityProviderScopeType) -> str:
    return value


def from_query_text(text: str) -> workloadIdentityProviderScopeType:
    return cast(workloadIdentityProviderScopeType, text)


def serialize_query(
    value: workloadIdentityProviderScopeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> workloadIdentityProviderScopeType:
    return from_query_text(el.text or "")
