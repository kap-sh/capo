"""Generated from Smithy shape ``com.amazonaws.iam#FeatureType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

FeatureType: TypeAlias = Literal[
    "RootCredentialsManagement",
    "RootSessions",
    "OrganizationIamResources",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> FeatureType:
    return cast(FeatureType, text)


def _deserialize_query(el: Element) -> FeatureType:
    return _from_query_text(el.text or "")
