"""Generated from Smithy shape ``com.amazonaws.ses#CreateCustomVerificationEmailTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ses.types.failure_redirection_url
    import capo_ses.types.from_address
    import capo_ses.types.subject
    import capo_ses.types.success_redirection_url
    import capo_ses.types.template_content
    import capo_ses.types.template_name


class CreateCustomVerificationEmailTemplateRequest(TypedDict, closed=True):
    template_name: "capo_ses.types.template_name.TemplateName"
    """<p>The name of the custom verification email template.</p>"""
    from_email_address: "capo_ses.types.from_address.FromAddress"
    """<p>The email address that the custom verification email is sent from.</p>"""
    template_subject: "capo_ses.types.subject.Subject"
    """<p>The subject line of the custom verification email.</p>"""
    template_content: "capo_ses.types.template_content.TemplateContent"
    """<p>The content of the custom verification email. The total size of the email must be less than 10 MB. The message body may contain HTML, with some limitations. For more information, see <a href="https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom">Custom Verification Email Frequently Asked Questions</a> in the <i>Amazon SES Developer Guide</i>.</p>"""
    success_redirection_url: (
        "capo_ses.types.success_redirection_url.SuccessRedirectionURL"
    )
    """<p>The URL that the recipient of the verification email is sent to if his or her address is successfully verified.</p>"""
    failure_redirection_url: (
        "capo_ses.types.failure_redirection_url.FailureRedirectionURL"
    )
    """<p>The URL that the recipient of the verification email is sent to if his or her address is not successfully verified.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateCustomVerificationEmailTemplateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TemplateName", str(value["template_name"])))
    pairs.append((f"{key_prefix}FromEmailAddress", str(value["from_email_address"])))
    pairs.append((f"{key_prefix}TemplateSubject", str(value["template_subject"])))
    pairs.append((f"{key_prefix}TemplateContent", str(value["template_content"])))
    pairs.append(
        (f"{key_prefix}SuccessRedirectionURL", str(value["success_redirection_url"]))
    )
    pairs.append(
        (f"{key_prefix}FailureRedirectionURL", str(value["failure_redirection_url"]))
    )
