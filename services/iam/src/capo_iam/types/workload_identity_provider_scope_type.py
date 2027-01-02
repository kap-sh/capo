"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityProviderScopeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

"""<p>Contains the scope a workload identity provider is created at, which is fixed at creation. <code>ACCOUNT</code> is your account and <code>ORGANIZATION</code> is your organization.</p>"""
workloadIdentityProviderScopeType: TypeAlias = Literal[
    "ACCOUNT",
    "ORGANIZATION",
]


# --- awsQuery ser/de ---
def _to_query_text(value: workloadIdentityProviderScopeType) -> str:
    return value


def _from_query_text(text: str) -> workloadIdentityProviderScopeType:
    return cast(workloadIdentityProviderScopeType, text)


def _serialize_query(
    value: workloadIdentityProviderScopeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> workloadIdentityProviderScopeType:
    return _from_query_text(el.text or "")
