"""Generated from Smithy shape ``com.amazonaws.ses#GetCustomVerificationEmailTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.failure_redirection_url
    import capo_ses.types.from_address
    import capo_ses.types.subject
    import capo_ses.types.success_redirection_url
    import capo_ses.types.template_content
    import capo_ses.types.template_name


class GetCustomVerificationEmailTemplateResponse(TypedDict, closed=True):
    template_name: NotRequired["capo_ses.types.template_name.TemplateName"]
    """<p>The name of the custom verification email template.</p>"""
    from_email_address: NotRequired["capo_ses.types.from_address.FromAddress"]
    """<p>The email address that the custom verification email is sent from.</p>"""
    template_subject: NotRequired["capo_ses.types.subject.Subject"]
    """<p>The subject line of the custom verification email.</p>"""
    template_content: NotRequired["capo_ses.types.template_content.TemplateContent"]
    """<p>The content of the custom verification email.</p>"""
    success_redirection_url: NotRequired[
        "capo_ses.types.success_redirection_url.SuccessRedirectionURL"
    ]
    """<p>The URL that the recipient of the verification email is sent to if his or her address is successfully verified.</p>"""
    failure_redirection_url: NotRequired[
        "capo_ses.types.failure_redirection_url.FailureRedirectionURL"
    ]
    """<p>The URL that the recipient of the verification email is sent to if his or her address is not successfully verified.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> GetCustomVerificationEmailTemplateResponse:
    out: GetCustomVerificationEmailTemplateResponse = {}  # type: ignore[typeddict-item]
    child_template_name = el.find("TemplateName")
    if child_template_name is not None:
        out["template_name"] = str(child_template_name.text or "")
    child_from_email_address = el.find("FromEmailAddress")
    if child_from_email_address is not None:
        out["from_email_address"] = str(child_from_email_address.text or "")
    child_template_subject = el.find("TemplateSubject")
    if child_template_subject is not None:
        out["template_subject"] = str(child_template_subject.text or "")
    child_template_content = el.find("TemplateContent")
    if child_template_content is not None:
        out["template_content"] = str(child_template_content.text or "")
    child_success_redirection_url = el.find("SuccessRedirectionURL")
    if child_success_redirection_url is not None:
        out["success_redirection_url"] = str(child_success_redirection_url.text or "")
    child_failure_redirection_url = el.find("FailureRedirectionURL")
    if child_failure_redirection_url is not None:
        out["failure_redirection_url"] = str(child_failure_redirection_url.text or "")
    return out
