"""Generated from Smithy shape ``com.amazonaws.sesv2#CustomVerificationEmailTemplatesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.custom_verification_email_template_metadata

CustomVerificationEmailTemplatesList: TypeAlias = list[
    "capo_sesv2.types.custom_verification_email_template_metadata.CustomVerificationEmailTemplateMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomVerificationEmailTemplatesList:
    import capo_sesv2.types.custom_verification_email_template_metadata

    out: CustomVerificationEmailTemplatesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sesv2.types.custom_verification_email_template_metadata._deserialize_json(
                item
            )
        )
    return out
