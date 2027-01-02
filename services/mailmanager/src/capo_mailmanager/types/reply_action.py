"""Generated from Smithy shape ``com.amazonaws.mailmanager#ReplyAction``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.action_failure_policy
    import capo_mailmanager.types.configuration_set_name
    import capo_mailmanager.types.iam_role_arn
    import capo_mailmanager.types.reply_engine
    import capo_mailmanager.types.reply_from_email_address
    import capo_mailmanager.types.reply_retry_time_minutes


class ReplyAction(TypedDict, closed=True):
    action_failure_policy: NotRequired[
        "capo_mailmanager.types.action_failure_policy.ActionFailurePolicy"
    ]
    """<p>A policy that states what to do in the case of failure. The action will fail if there are configuration errors. For example, the engine no longer exists.</p>"""
    role_arn: "capo_mailmanager.types.iam_role_arn.IamRoleArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role to use to invoke the engine and to send the reply.</p>"""
    engine: "capo_mailmanager.types.reply_engine.ReplyEngine"
    """<p>The engine that generates the reply.</p>"""
    from_email_address: (
        "capo_mailmanager.types.reply_from_email_address.ReplyFromEmailAddress"
    )
    """<p>The email address that the reply is sent from. You can include a display name. For example, <code>Example Support &lt;support@example.com&gt;</code>. The value can have a maximum of 998 characters and cannot contain carriage returns or line feeds.</p>"""
    retry_time_minutes: NotRequired[
        "capo_mailmanager.types.reply_retry_time_minutes.ReplyRetryTimeMinutes"
    ]
    """<p>The maximum time in minutes that the email processing can be retried if the reply fails. The maximum value is 2160 minutes (36 hours).</p>"""
    configuration_set_name: NotRequired[
        "capo_mailmanager.types.configuration_set_name.ConfigurationSetName"
    ]
    """<p>The name of the Amazon SES configuration set to use when sending the reply.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplyAction) -> dict:
    out: dict = {}
    if "action_failure_policy" in value:
        import capo_mailmanager.types.action_failure_policy

        out["ActionFailurePolicy"] = (
            capo_mailmanager.types.action_failure_policy._serialize_aws_json_1_0(
                value["action_failure_policy"]
            )
        )
    out["RoleArn"] = value["role_arn"]
    import capo_mailmanager.types.reply_engine

    out["Engine"] = capo_mailmanager.types.reply_engine._serialize_aws_json_1_0(
        value["engine"]
    )
    out["FromEmailAddress"] = value["from_email_address"]
    if "retry_time_minutes" in value:
        out["RetryTimeMinutes"] = value["retry_time_minutes"]
    if "configuration_set_name" in value:
        out["ConfigurationSetName"] = value["configuration_set_name"]
    return out


def _deserialize_aws_json_1_0(data: dict) -> ReplyAction:
    out: ReplyAction = {}  # type: ignore[typeddict-item]
    if data.get("ActionFailurePolicy") is not None:
        import capo_mailmanager.types.action_failure_policy

        out["action_failure_policy"] = (
            capo_mailmanager.types.action_failure_policy._deserialize_aws_json_1_0(
                data["ActionFailurePolicy"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    if data.get("Engine") is not None:
        import capo_mailmanager.types.reply_engine

        out["engine"] = capo_mailmanager.types.reply_engine._deserialize_aws_json_1_0(
            data["Engine"]
        )
    else:
        out["engine"] = {"$unknown": {"name": ""}}
    if data.get("FromEmailAddress") is not None:
        out["from_email_address"] = data["FromEmailAddress"]
    else:
        out["from_email_address"] = ""
    if data.get("RetryTimeMinutes") is not None:
        out["retry_time_minutes"] = data["RetryTimeMinutes"]
    if data.get("ConfigurationSetName") is not None:
        out["configuration_set_name"] = data["ConfigurationSetName"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ReplyAction) -> dict:
    out: dict = {}
    if "action_failure_policy" in value:
        import capo_mailmanager.types.action_failure_policy

        out["ActionFailurePolicy"] = (
            capo_mailmanager.types.action_failure_policy._serialize_cbor(
                value["action_failure_policy"]
            )
        )
    out["RoleArn"] = value["role_arn"]
    import capo_mailmanager.types.reply_engine

    out["Engine"] = capo_mailmanager.types.reply_engine._serialize_cbor(value["engine"])
    out["FromEmailAddress"] = value["from_email_address"]
    if "retry_time_minutes" in value:
        out["RetryTimeMinutes"] = value["retry_time_minutes"]
    if "configuration_set_name" in value:
        out["ConfigurationSetName"] = value["configuration_set_name"]
    return out


def _deserialize_cbor(data: dict) -> ReplyAction:
    out: ReplyAction = {}  # type: ignore[typeddict-item]
    if data.get("ActionFailurePolicy") is not None:
        import capo_mailmanager.types.action_failure_policy

        out["action_failure_policy"] = (
            capo_mailmanager.types.action_failure_policy._deserialize_cbor(
                data["ActionFailurePolicy"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    if data.get("Engine") is not None:
        import capo_mailmanager.types.reply_engine

        out["engine"] = capo_mailmanager.types.reply_engine._deserialize_cbor(
            data["Engine"]
        )
    else:
        out["engine"] = {"$unknown": {"name": ""}}
    if data.get("FromEmailAddress") is not None:
        out["from_email_address"] = data["FromEmailAddress"]
    else:
        out["from_email_address"] = ""
    if data.get("RetryTimeMinutes") is not None:
        out["retry_time_minutes"] = data["RetryTimeMinutes"]
    if data.get("ConfigurationSetName") is not None:
        out["configuration_set_name"] = data["ConfigurationSetName"]
    return out


def _redact_sensitive(value: ReplyAction) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "from_email_address" in value:
        out["from_email_address"] = "*** Sensitive Data Redacted ***"
    return out
