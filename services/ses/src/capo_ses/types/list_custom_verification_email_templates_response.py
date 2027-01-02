"""Generated from Smithy shape ``com.amazonaws.ses#ListCustomVerificationEmailTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.custom_verification_email_templates
    import capo_ses.types.next_token


class ListCustomVerificationEmailTemplatesResponse(TypedDict, closed=True):
    custom_verification_email_templates: NotRequired[
        "capo_ses.types.custom_verification_email_templates.CustomVerificationEmailTemplates"
    ]
    """<p>A list of the custom verification email templates that exist in your account.</p>"""
    next_token: NotRequired["capo_ses.types.next_token.NextToken"]
    """<p>A token indicating that there are additional custom verification email templates available to be listed. Pass this token to a subsequent call to <code>ListTemplates</code> to retrieve the next 50 custom verification email templates.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListCustomVerificationEmailTemplatesResponse:
    out: ListCustomVerificationEmailTemplatesResponse = {}  # type: ignore[typeddict-item]
    child_custom_verification_email_templates = el.find(
        "CustomVerificationEmailTemplates"
    )
    if child_custom_verification_email_templates is not None:
        import capo_ses.types.custom_verification_email_templates

        out["custom_verification_email_templates"] = (
            capo_ses.types.custom_verification_email_templates._deserialize_query(
                child_custom_verification_email_templates
            )
        )
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
