"""Generated from Smithy shape ``com.amazonaws.wafregional#RuleUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_action
    import capo_waf_regional.types.predicate


class RuleUpdate(TypedDict, closed=True):
    action: "capo_waf_regional.types.change_action.ChangeAction"
    """<p>Specify <code>INSERT</code> to add a <code>Predicate</code> to a <code>Rule</code>. Use <code>DELETE</code> to remove a <code>Predicate</code> from a <code>Rule</code>.</p>"""
    predicate: "capo_waf_regional.types.predicate.Predicate"
    """<p>The ID of the <code>Predicate</code> (such as an <code>IPSet</code>) that you want to add to a <code>Rule</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RuleUpdate) -> dict:
    out: dict = {}
    import capo_waf_regional.types.change_action

    out["Action"] = capo_waf_regional.types.change_action._serialize_aws_json_1_1(
        value["action"]
    )
    import capo_waf_regional.types.predicate

    out["Predicate"] = capo_waf_regional.types.predicate._serialize_aws_json_1_1(
        value["predicate"]
    )
    return out
