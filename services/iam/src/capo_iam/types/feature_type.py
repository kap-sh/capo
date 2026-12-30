"""Generated from Smithy shape ``com.amazonaws.iam#FeatureType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

FeatureType: TypeAlias = Literal[
    "RootCredentialsManagement",
    "RootSessions",
    "OrganizationIamResources",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> FeatureType:
    return cast(FeatureType, text)


def deserialize_query(el: Element) -> FeatureType:
    return from_query_text(el.text or "")
