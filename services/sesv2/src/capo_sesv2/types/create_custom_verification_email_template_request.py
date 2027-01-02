"""Generated from Smithy shape ``com.amazonaws.sesv2#CreateCustomVerificationEmailTemplateRequest``."""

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


class CreateCustomVerificationEmailTemplateRequest(TypedDict, closed=True):
    template_name: "capo_sesv2.types.email_template_name.EmailTemplateName"
    """<p>The name of the custom verification email template.</p>"""
    from_email_address: "capo_sesv2.types.email_address.EmailAddress"
    """<p>The email address that the custom verification email is sent from.</p>"""
    template_subject: "capo_sesv2.types.email_template_subject.EmailTemplateSubject"
    """<p>The subject line of the custom verification email.</p>"""
    template_content: "capo_sesv2.types.template_content.TemplateContent"
    """<p>The content of the custom verification email. The total size of the email must be less than 10 MB. The message body may contain HTML, with some limitations. For more information, see <a href="https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom-faq">Custom verification email frequently asked questions</a> in the <i>Amazon SES Developer Guide</i>.</p>"""
    tags: NotRequired["capo_sesv2.types.tag_list.TagList"]
    """<p>An array of objects that define the tags (keys and values) to associate with the custom verification email template.</p>"""
    success_redirection_url: (
        "capo_sesv2.types.success_redirection_url.SuccessRedirectionURL"
    )
    """<p>The URL that the recipient of the verification email is sent to if his or her address is successfully verified.</p>"""
    failure_redirection_url: (
        "capo_sesv2.types.failure_redirection_url.FailureRedirectionURL"
    )
    """<p>The URL that the recipient of the verification email is sent to if his or her address is not successfully verified.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateCustomVerificationEmailTemplateRequest) -> dict:
    out: dict = {}
    out["TemplateName"] = value["template_name"]
    out["FromEmailAddress"] = value["from_email_address"]
    out["TemplateSubject"] = value["template_subject"]
    out["TemplateContent"] = value["template_content"]
    if "tags" in value:
        import capo_sesv2.types.tag_list

        out["Tags"] = capo_sesv2.types.tag_list._serialize_json(value["tags"])
    out["SuccessRedirectionURL"] = value["success_redirection_url"]
    out["FailureRedirectionURL"] = value["failure_redirection_url"]
    return out
