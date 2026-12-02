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
def to_query_text(value: invalidWorkloadIdentityConfigurationReason) -> str:
    return value


def from_query_text(text: str) -> invalidWorkloadIdentityConfigurationReason:
    return cast(invalidWorkloadIdentityConfigurationReason, text)


def serialize_query(
    value: invalidWorkloadIdentityConfigurationReason,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> invalidWorkloadIdentityConfigurationReason:
    return from_query_text(el.text or "")
