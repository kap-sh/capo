"""Generated from Smithy shape ``com.amazonaws.mailmanager#UpdateRuleSetRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.rule_set_id
    import capo_mailmanager.types.rule_set_name
    import capo_mailmanager.types.rules


class UpdateRuleSetRequest(TypedDict, closed=True):
    rule_set_id: "capo_mailmanager.types.rule_set_id.RuleSetId"
    """<p>The identifier of a rule set you want to update.</p>"""
    rule_set_name: NotRequired["capo_mailmanager.types.rule_set_name.RuleSetName"]
    """<p>A user-friendly name for the rule set resource.</p>"""
    rules: NotRequired["capo_mailmanager.types.rules.Rules"]
    """<p>A new set of rules to replace the current rules of the rule set—these rules will override all the rules of the rule set.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateRuleSetRequest) -> dict:
    out: dict = {}
    out["RuleSetId"] = value["rule_set_id"]
    if "rule_set_name" in value:
        out["RuleSetName"] = value["rule_set_name"]
    if "rules" in value:
        import capo_mailmanager.types.rules

        out["Rules"] = capo_mailmanager.types.rules._serialize_aws_json_1_0(
            value["rules"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateRuleSetRequest) -> dict:
    out: dict = {}
    out["RuleSetId"] = value["rule_set_id"]
    if "rule_set_name" in value:
        out["RuleSetName"] = value["rule_set_name"]
    if "rules" in value:
        import capo_mailmanager.types.rules

        out["Rules"] = capo_mailmanager.types.rules._serialize_cbor(value["rules"])
    return out


def _redact_sensitive(value: UpdateRuleSetRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rules" in value:
        import capo_mailmanager.types.rules

        out["rules"] = capo_mailmanager.types.rules._redact_sensitive(value["rules"])
    return out
