"""Generated from Smithy shape ``com.amazonaws.sts#invalidAttestationDocumentReason``."""

from typing import Literal, TypeAlias, cast

from capo_sts._protocol.xml import Element

invalidAttestationDocumentReason: TypeAlias = Literal[
    "providerNotFound",
    "cannotParse",
    "duplicateKey",
    "invalidKey",
    "invalidValue",
    "tooLarge",
    "unexpectedAttestation",
    "unresolvedTemplateVariable",
]


# --- awsQuery ser/de ---
def to_query_text(value: invalidAttestationDocumentReason) -> str:
    return value


def from_query_text(text: str) -> invalidAttestationDocumentReason:
    return cast(invalidAttestationDocumentReason, text)


def serialize_query(
    value: invalidAttestationDocumentReason, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_query_text(value)))


def deserialize_query(el: Element) -> invalidAttestationDocumentReason:
    return from_query_text(el.text or "")
