"""Generated from Smithy shape ``com.amazonaws.sesv2#EmailAddressValidationConfidenceVerdictThreshold``."""

from typing import Literal, TypeAlias, cast

"""<p>The lowest email address validation confidence for which Amazon SES imports a contact:</p> <ul> <li> <p> <code>MEDIUM</code> – Imports contacts whose addresses have medium or high delivery likelihood.</p> </li> <li> <p> <code>HIGH</code> – Imports only contacts whose addresses have high delivery likelihood.</p> </li> <li> <p> <code>MANAGED</code> – Amazon SES manages the threshold. Amazon SES imports contacts whose addresses have medium or high delivery likelihood, the same as <code>MEDIUM</code>.</p> </li> </ul>"""
EmailAddressValidationConfidenceVerdictThreshold: TypeAlias = Literal[
    "MEDIUM",
    "HIGH",
    "MANAGED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EmailAddressValidationConfidenceVerdictThreshold) -> str:
    return value


def _deserialize_json(data: str) -> EmailAddressValidationConfidenceVerdictThreshold:
    return cast(EmailAddressValidationConfidenceVerdictThreshold, data)
