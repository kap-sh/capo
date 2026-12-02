"""Generated from Smithy shape ``com.amazonaws.sts#InvalidAttestationDocumentException``."""

from typing import TYPE_CHECKING

import zapros
from typing_extensions import TypedDict

from capo_sts._protocol.xml import Element
from capo_sts.errors import ServiceError

if TYPE_CHECKING:
    import capo_sts.types.invalid_attestation_document_message
    import capo_sts.types.invalid_attestation_document_reason


class InvalidAttestationDocumentException_(TypedDict, closed=True):
    message: "capo_sts.types.invalid_attestation_document_message.invalidAttestationDocumentMessage"
    reason: "capo_sts.types.invalid_attestation_document_reason.invalidAttestationDocumentReason"
    """<p>Why Amazon Web Services STS can't use the attestation document. The value is one of the following:</p> <ul> <li> <p> <code>providerNotFound</code> – Amazon Web Services STS has no attestation rules for the calling service, so the calling service can't attest workloads.</p> </li> <li> <p> <code>cannotParse</code> – The document is empty or isn't a single JSON object.</p> </li> <li> <p> <code>tooLarge</code> – The document is longer than 2,048 characters. This reason is also returned when the context assertion built from the document is too large to pass to <code>AssumeRole</code>.</p> </li> <li> <p> <code>invalidKey</code> – A key isn't in a valid format.</p> </li> <li> <p> <code>unexpectedAttestation</code> – The document contains a key that the calling service can't attest.</p> </li> <li> <p> <code>invalidValue</code> – The document has no keys, or a value is empty, isn't of the type that the key expects, or contains characters that aren't allowed.</p> </li> <li> <p> <code>duplicateKey</code> – Two keys are the same when you ignore case. This reason is also returned when the document repeats a key that the workload identity template uses.</p> </li> <li> <p> <code>unresolvedTemplateVariable</code> – The workload identity template uses an attested value that the document doesn't contain.</p> </li> </ul>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: InvalidAttestationDocumentException_,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}Message", str(value["message"])))
    import capo_sts.types.invalid_attestation_document_reason

    capo_sts.types.invalid_attestation_document_reason.serialize_query(
        value["reason"], pairs, f"{key_prefix}reason"
    )


def deserialize_query(el: Element) -> InvalidAttestationDocumentException_:
    out: InvalidAttestationDocumentException_ = {}  # type: ignore[typeddict-item]
    child_message = el.find("Message")
    if child_message is not None:
        out["message"] = str(child_message.text or "")
    else:
        out["message"] = ""
    child_reason = el.find("reason")
    if child_reason is not None:
        import capo_sts.types.invalid_attestation_document_reason

        out["reason"] = (
            capo_sts.types.invalid_attestation_document_reason.deserialize_query(
                child_reason
            )
        )
    else:
        import typing

        out["reason"] = typing.cast(
            "capo_sts.types.invalid_attestation_document_reason.invalidAttestationDocumentReason",
            "",
        )
    return out


class InvalidAttestationDocumentException(ServiceError):
    """Modeled error for Smithy shape ``com.amazonaws.sts#InvalidAttestationDocumentException``."""

    code: str | None = "InvalidAttestationDocumentException"

    def __init__(
        self,
        data: InvalidAttestationDocumentException_,
        message: str | None = None,
        *,
        response: zapros.Response,
    ):
        super().__init__(
            "client",
            is_throttling_error=False,
            is_retryable=False,
            code="InvalidAttestationDocumentException",
            message=message,
            response=response,
        )
        self.data = data

    @classmethod
    def from_query(
        cls, el: Element, message: str | None = None, *, response: zapros.Response
    ) -> "InvalidAttestationDocumentException":
        return cls(deserialize_query(el), message, response=response)
