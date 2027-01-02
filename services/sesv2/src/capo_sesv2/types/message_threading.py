"""Generated from Smithy shape ``com.amazonaws.sesv2#MessageThreading``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.feature_status
    import capo_sesv2.types.mail_manager_rule_set_arn
    import capo_sesv2.types.reply_to_display_name
    import capo_sesv2.types.reply_to_local_part_prefix


class MessageThreading(TypedDict, closed=True):
    status: NotRequired["capo_sesv2.types.feature_status.FeatureStatus"]
    """<p>Specifies whether message threading is enabled for the configuration set. If the value is <code>ENABLED</code>, Amazon SES API v2 applies message threading to the emails that you send using the configuration set. If the value is <code>DISABLED</code>, Amazon SES API v2 does not apply message threading, and removes any <code>X-SES-CONVERSATION-ID</code> header from your emails. You must specify this value when you create a configuration set that uses message threading.</p>"""
    reply_to_local_part_prefix: NotRequired[
        "capo_sesv2.types.reply_to_local_part_prefix.ReplyToLocalPartPrefix"
    ]
    """<p>The prefix of the local part of the <code>Reply-To</code> address that Amazon SES API v2 adds to your emails. Amazon SES API v2 adds a hyphen and a unique token after the prefix. For example, the prefix <code>support</code> results in a local part such as <code>support-kNq7z3xQ1FbTvY8m_cPqRs2LwXaHdEuJgVoTiZbK</code>.</p> <p>The prefix can have a maximum of 16 characters. It can contain letters (A-Z, a-z), digits (0-9), hyphens (-), and underscores (_). It must start and end with a letter or a digit. An empty value, or no value, means that the local part has the token only.</p>"""
    reply_to_display_name: NotRequired[
        "capo_sesv2.types.reply_to_display_name.ReplyToDisplayName"
    ]
    r"""<p>The display name that Amazon SES API v2 adds to the <code>Reply-To</code> header of your emails. Email clients show this name next to the reply address. For example, the display name <code>Example Support</code> results in the header <code>Reply-To: Example Support <support-kNq7z3xQ1FbTvY8m_cPqRs2LwXaHdEuJgVoTiZbK@mail.example.com></code>.</p> <p>The display name can have a maximum of 64 characters. It cannot contain carriage returns, line feeds, double quotes ("), or backslashes (\). An empty value, or no value, means that Amazon SES API v2 does not add a display name.</p>"""
    reply_rule_set_arn: NotRequired[
        "capo_sesv2.types.mail_manager_rule_set_arn.MailManagerRuleSetArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Mail Manager rule set that processes the replies to your emails. The rule set must exist in your account, in the same Amazon Web Services Region and partition as the configuration set. For example, <code>arn:aws:ses:us-east-1:123456789012:mailmanager-rule-set/rs-wpdy6onuostm2jc5eluoqv61</code>.</p> <p>You must specify this value when you create a configuration set that uses message threading.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MessageThreading) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sesv2.types.feature_status

        out["Status"] = capo_sesv2.types.feature_status._serialize_json(value["status"])
    if "reply_to_local_part_prefix" in value:
        out["ReplyToLocalPartPrefix"] = value["reply_to_local_part_prefix"]
    if "reply_to_display_name" in value:
        out["ReplyToDisplayName"] = value["reply_to_display_name"]
    if "reply_rule_set_arn" in value:
        out["ReplyRuleSetArn"] = value["reply_rule_set_arn"]
    return out


def _deserialize_json(data: dict) -> MessageThreading:
    out: MessageThreading = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sesv2.types.feature_status

        out["status"] = capo_sesv2.types.feature_status._deserialize_json(
            data["Status"]
        )
    if data.get("ReplyToLocalPartPrefix") is not None:
        out["reply_to_local_part_prefix"] = data["ReplyToLocalPartPrefix"]
    if data.get("ReplyToDisplayName") is not None:
        out["reply_to_display_name"] = data["ReplyToDisplayName"]
    if data.get("ReplyRuleSetArn") is not None:
        out["reply_rule_set_arn"] = data["ReplyRuleSetArn"]
    return out
