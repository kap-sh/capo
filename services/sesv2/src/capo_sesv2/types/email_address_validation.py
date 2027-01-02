"""Generated from Smithy shape ``com.amazonaws.sesv2#EmailAddressValidation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_address_validation_confidence_verdict_threshold
    import capo_sesv2.types.feature_status


class EmailAddressValidation(TypedDict, closed=True):
    status: "capo_sesv2.types.feature_status.FeatureStatus"
    """<p>Specifies whether Amazon SES validates the email addresses of the import job. If the value is <code>ENABLED</code>, Amazon SES validates each email address before it imports the contact. If the value is <code>DISABLED</code>, Amazon SES imports the contacts without validation and ignores <code>ConfidenceVerdictThreshold</code>.</p>"""
    confidence_verdict_threshold: NotRequired[
        "capo_sesv2.types.email_address_validation_confidence_verdict_threshold.EmailAddressValidationConfidenceVerdictThreshold"
    ]
    """<p>The lowest email address validation confidence for which Amazon SES imports a contact. If you don't specify a value, Amazon SES uses <code>MANAGED</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EmailAddressValidation) -> dict:
    out: dict = {}
    import capo_sesv2.types.feature_status

    out["Status"] = capo_sesv2.types.feature_status._serialize_json(value["status"])
    if "confidence_verdict_threshold" in value:
        import capo_sesv2.types.email_address_validation_confidence_verdict_threshold

        out["ConfidenceVerdictThreshold"] = (
            capo_sesv2.types.email_address_validation_confidence_verdict_threshold._serialize_json(
                value["confidence_verdict_threshold"]
            )
        )
    return out


def _deserialize_json(data: dict) -> EmailAddressValidation:
    out: EmailAddressValidation = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sesv2.types.feature_status

        out["status"] = capo_sesv2.types.feature_status._deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast("capo_sesv2.types.feature_status.FeatureStatus", "")
    if data.get("ConfidenceVerdictThreshold") is not None:
        import capo_sesv2.types.email_address_validation_confidence_verdict_threshold

        out["confidence_verdict_threshold"] = (
            capo_sesv2.types.email_address_validation_confidence_verdict_threshold._deserialize_json(
                data["ConfidenceVerdictThreshold"]
            )
        )
    return out
