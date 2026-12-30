"""Generated from Smithy shape ``com.amazonaws.sts#invalidWorkloadIdentityConfigurationReason``."""

from typing import Literal, TypeAlias, cast

from capo_sts._protocol.xml import Element

invalidWorkloadIdentityConfigurationReason: TypeAlias = Literal[
    "unrenderableTemplate",
    "identifierTooLarge",
    "caseOnlyDuplicateTagKeys",
    "unsupportedTagKeyCharacters",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> invalidWorkloadIdentityConfigurationReason:
    return cast(invalidWorkloadIdentityConfigurationReason, text)


def deserialize_query(el: Element) -> invalidWorkloadIdentityConfigurationReason:
    return from_query_text(el.text or "")
