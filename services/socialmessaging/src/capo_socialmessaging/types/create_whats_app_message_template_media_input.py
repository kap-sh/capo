"""Generated from Smithy shape ``com.amazonaws.socialmessaging#CreateWhatsAppMessageTemplateMediaInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.linked_whats_app_business_account_id
    import capo_socialmessaging.types.s3_file


class CreateWhatsAppMessageTemplateMediaInput(TypedDict, closed=True):
    id: "capo_socialmessaging.types.linked_whats_app_business_account_id.LinkedWhatsAppBusinessAccountId"
    """<p>The ID of the WhatsApp Business Account associated with this media upload.</p>"""
    source_s3_file: NotRequired["capo_socialmessaging.types.s3_file.S3File"]


# --- restJson1 ser/de ---
def _serialize_json(value: CreateWhatsAppMessageTemplateMediaInput) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    if "source_s3_file" in value:
        import capo_socialmessaging.types.s3_file

        out["sourceS3File"] = capo_socialmessaging.types.s3_file._serialize_json(
            value["source_s3_file"]
        )
    return out


def _redact_sensitive(value: CreateWhatsAppMessageTemplateMediaInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "source_s3_file" in value:
        out["source_s3_file"] = "*** Sensitive Data Redacted ***"
    return out
