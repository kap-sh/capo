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
def _from_query_text(text: str) -> invalidWorkloadIdentityConfigurationReason:
    return cast(invalidWorkloadIdentityConfigurationReason, text)


def _deserialize_query(el: Element) -> invalidWorkloadIdentityConfigurationReason:
    return _from_query_text(el.text or "")
