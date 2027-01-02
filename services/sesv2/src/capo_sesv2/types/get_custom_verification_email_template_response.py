"""Generated from Smithy shape ``com.amazonaws.sesv2#GetCustomVerificationEmailTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.email_address
    import capo_sesv2.types.email_template_name
    import capo_sesv2.types.email_template_subject
    import capo_sesv2.types.failure_redirection_url
    import capo_sesv2.types.success_redirection_url
    import capo_sesv2.types.tag_list
    import capo_sesv2.types.template_content


class GetCustomVerificationEmailTemplateResponse(TypedDict, closed=True):
    template_name: NotRequired["capo_sesv2.types.email_template_name.EmailTemplateName"]
    """<p>The name of the custom verification email template.</p>"""
    from_email_address: NotRequired["capo_sesv2.types.email_address.EmailAddress"]
    """<p>The email address that the custom verification email is sent from.</p>"""
    template_subject: NotRequired[
        "capo_sesv2.types.email_template_subject.EmailTemplateSubject"
    ]
    """<p>The subject line of the custom verification email.</p>"""
    template_content: NotRequired["capo_sesv2.types.template_content.TemplateContent"]
    """<p>The content of the custom verification email.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>An array of objects that define the tags (keys and values) that are associated with the custom verification email template.</p>"""
    success_redirection_url: NotRequired[
        "capo_sesv2.types.success_redirection_url.SuccessRedirectionURL"
    ]
    """<p>The URL that the recipient of the verification email is sent to if his or her address is successfully verified.</p>"""
    failure_redirection_url: NotRequired[
        "capo_sesv2.types.failure_redirection_url.FailureRedirectionURL"
    ]
    """<p>The URL that the recipient of the verification email is sent to if his or her address is not successfully verified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCustomVerificationEmailTemplateResponse:
    out: GetCustomVerificationEmailTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("FromEmailAddress") is not None:
        out["from_email_address"] = data["FromEmailAddress"]
    if data.get("TemplateSubject") is not None:
        out["template_subject"] = data["TemplateSubject"]
    if data.get("TemplateContent") is not None:
        out["template_content"] = data["TemplateContent"]
    if data.get("Tags") is not None:
        import capo_sesv2.types.tag_list

        out["tags"] = capo_sesv2.types.tag_list._deserialize_json(data["Tags"])
    if data.get("SuccessRedirectionURL") is not None:
        out["success_redirection_url"] = data["SuccessRedirectionURL"]
    if data.get("FailureRedirectionURL") is not None:
        out["failure_redirection_url"] = data["FailureRedirectionURL"]
    return out
