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
def from_query_text(text: str) -> invalidAttestationDocumentReason:
    return cast(invalidAttestationDocumentReason, text)


def deserialize_query(el: Element) -> invalidAttestationDocumentReason:
    return from_query_text(el.text or "")
