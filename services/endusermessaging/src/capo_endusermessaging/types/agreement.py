"""Generated from Smithy shape ``com.amazonaws.endusermessaging#Agreement``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_endusermessaging.types.agreement_name
    import capo_endusermessaging.types.agreement_status
    import capo_endusermessaging.types.agreement_url
    import capo_endusermessaging.types.agreement_version


class Agreement(TypedDict, closed=True):
    agreement_name: "capo_endusermessaging.types.agreement_name.AgreementName"
    """<p>The name of the agreement.</p>"""
    agreement_version: "capo_endusermessaging.types.agreement_version.AgreementVersion"
    """<p>The version of the agreement.</p>"""
    agreement_url: NotRequired["capo_endusermessaging.types.agreement_url.AgreementUrl"]
    """<p>A presigned URL for the agreement document. The URL expires after 1 hour. The response includes it only when you request the document, for example with GetAgreement.</p>"""
    agreement_status: "capo_endusermessaging.types.agreement_status.AgreementStatus"
    """<p>The status of the agreement: ACTIVE, INACTIVE, or ARCHIVED.</p>"""
    archived_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the agreement was archived.</p>"""
    effective_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the agreement takes effect.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the agreement expires.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Agreement:
    out: Agreement = {}  # type: ignore[typeddict-item]
    if data.get("agreementName") is not None:
        out["agreement_name"] = data["agreementName"]
    else:
        out["agreement_name"] = ""
    if data.get("agreementVersion") is not None:
        out["agreement_version"] = data["agreementVersion"]
    else:
        out["agreement_version"] = ""
    if data.get("agreementUrl") is not None:
        out["agreement_url"] = data["agreementUrl"]
    if data.get("agreementStatus") is not None:
        import capo_endusermessaging.types.agreement_status

        out["agreement_status"] = (
            capo_endusermessaging.types.agreement_status._deserialize_json(
                data["agreementStatus"]
            )
        )
    else:
        import typing

        out["agreement_status"] = typing.cast(
            "capo_endusermessaging.types.agreement_status.AgreementStatus", ""
        )
    if data.get("archivedAt") is not None:
        import capo_endusermessaging.types._prelude.timestamp

        out["archived_at"] = (
            capo_endusermessaging.types._prelude.timestamp._deserialize_json(
                data["archivedAt"]
            )
        )
    if data.get("effectiveAt") is not None:
        import capo_endusermessaging.types._prelude.timestamp

        out["effective_at"] = (
            capo_endusermessaging.types._prelude.timestamp._deserialize_json(
                data["effectiveAt"]
            )
        )
    if data.get("expiresAt") is not None:
        import capo_endusermessaging.types._prelude.timestamp

        out["expires_at"] = (
            capo_endusermessaging.types._prelude.timestamp._deserialize_json(
                data["expiresAt"]
            )
        )
    return out


def _redact_sensitive(value: Agreement) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agreement_url" in value:
        out["agreement_url"] = "*** Sensitive Data Redacted ***"
    return out
