"""Generated from Smithy shape ``com.amazonaws.iam#workloadIdentityProviderSchemeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

"""<p>Contains the naming scheme of the identifiers minted under a workload identity provider.</p> <ul> <li> <p> <code>SPIFFE</code> – Renders the identifier in the form defined by SPIFFE (Secure Production Identity Framework For Everyone), an open standard for workload identity, rooted at the provider's <code>WorkloadIdentityDomain</code>.</p> </li> <li> <p> <code>NONE</code> – Renders the path alone, with neither the <code>spiffe://</code> prefix nor the domain.</p> </li> </ul>"""
workloadIdentityProviderSchemeType: TypeAlias = Literal[
    "NONE",
    "SPIFFE",
]


# --- awsQuery ser/de ---
def to_query_text(value: workloadIdentityProviderSchemeType) -> str:
    return value


def from_query_text(text: str) -> workloadIdentityProviderSchemeType:
    return cast(workloadIdentityProviderSchemeType, text)


def serialize_query(
    value: workloadIdentityProviderSchemeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> workloadIdentityProviderSchemeType:
    return from_query_text(el.text or "")
