"""Generated from Smithy shape ``com.amazonaws.ses#UpdateCustomVerificationEmailTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ses.types.failure_redirection_url
    import capo_ses.types.from_address
    import capo_ses.types.subject
    import capo_ses.types.success_redirection_url
    import capo_ses.types.template_content
    import capo_ses.types.template_name


class UpdateCustomVerificationEmailTemplateRequest(TypedDict, closed=True):
    template_name: "capo_ses.types.template_name.TemplateName"
    """<p>The name of the custom verification email template to update.</p>"""
    from_email_address: NotRequired["capo_ses.types.from_address.FromAddress"]
    """<p>The email address that the custom verification email is sent from.</p>"""
    template_subject: NotRequired["capo_ses.types.subject.Subject"]
    """<p>The subject line of the custom verification email.</p>"""
    template_content: NotRequired["capo_ses.types.template_content.TemplateContent"]
    """<p>The content of the custom verification email. The total size of the email must be less than 10 MB. The message body may contain HTML, with some limitations. For more information, see <a href="https://docs.aws.amazon.com/ses/latest/dg/creating-identities.html#send-email-verify-address-custom">Custom Verification Email Frequently Asked Questions</a> in the <i>Amazon SES Developer Guide</i>.</p>"""
    success_redirection_url: NotRequired[
        "capo_ses.types.success_redirection_url.SuccessRedirectionURL"
    ]
    """<p>The URL that the recipient of the verification email is sent to if his or her address is successfully verified.</p>"""
    failure_redirection_url: NotRequired[
        "capo_ses.types.failure_redirection_url.FailureRedirectionURL"
    ]
    """<p>The URL that the recipient of the verification email is sent to if his or her address is not successfully verified.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateCustomVerificationEmailTemplateRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}TemplateName", str(value["template_name"])))
    if "from_email_address" in value:
        pairs.append(
            (f"{key_prefix}FromEmailAddress", str(value["from_email_address"]))
        )
    if "template_subject" in value:
        pairs.append((f"{key_prefix}TemplateSubject", str(value["template_subject"])))
    if "template_content" in value:
        pairs.append((f"{key_prefix}TemplateContent", str(value["template_content"])))
    if "success_redirection_url" in value:
        pairs.append(
            (
                f"{key_prefix}SuccessRedirectionURL",
                str(value["success_redirection_url"]),
            )
        )
    if "failure_redirection_url" in value:
        pairs.append(
            (
                f"{key_prefix}FailureRedirectionURL",
                str(value["failure_redirection_url"]),
            )
        )
