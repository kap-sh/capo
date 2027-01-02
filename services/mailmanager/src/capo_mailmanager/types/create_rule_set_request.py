"""Generated from Smithy shape ``com.amazonaws.mailmanager#CreateRuleSetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.idempotency_token
    import capo_mailmanager.types.rule_set_name
    import capo_mailmanager.types.rules
    import capo_mailmanager.types.tag_list


class CreateRuleSetRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_mailmanager.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique token that Amazon SES uses to recognize subsequent retries of the same request.</p>"""
    rule_set_name: "capo_mailmanager.types.rule_set_name.RuleSetName"
    """<p>A user-friendly name for the rule set.</p>"""
    rules: "capo_mailmanager.types.rules.Rules"
    """<p>Conditional rules that are evaluated for determining actions on email.</p>"""
    tags: NotRequired["capo_mailmanager.types.tag_list.TagList"]
    """<p>The tags used to organize, track, or control access for the resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateRuleSetRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["RuleSetName"] = value["rule_set_name"]
    import capo_mailmanager.types.rules

    out["Rules"] = capo_mailmanager.types.rules._serialize_aws_json_1_0(value["rules"])
    if "tags" in value:
        import capo_mailmanager.types.tag_list

        out["Tags"] = capo_mailmanager.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateRuleSetRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["RuleSetName"] = value["rule_set_name"]
    import capo_mailmanager.types.rules

    out["Rules"] = capo_mailmanager.types.rules._serialize_cbor(value["rules"])
    if "tags" in value:
        import capo_mailmanager.types.tag_list

        out["Tags"] = capo_mailmanager.types.tag_list._serialize_cbor(value["tags"])
    return out


def _redact_sensitive(value: CreateRuleSetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rules" in value:
        import capo_mailmanager.types.rules

        out["rules"] = capo_mailmanager.types.rules._redact_sensitive(value["rules"])
    return out
