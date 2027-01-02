"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRegionalRulePredicateListDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean
    import capo_securityhub.types.non_empty_string


class AwsWafRegionalRulePredicateListDetails(TypedDict, closed=True):
    data_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A unique identifier for a predicate in a rule, such as <code>ByteMatchSetId</code> or <code>IPSetId</code>. </p>"""
    negated: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Specifies if you want WAF to allow, block, or count requests based on the settings in the <code>ByteMatchSet</code>, <code>IPSet</code>, <code>SqlInjectionMatchSet</code>, <code>XssMatchSet</code>, <code>RegexMatchSet</code>, <code>GeoMatchSet</code>, or <code>SizeConstraintSet</code>. </p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of predicate in a rule, such as <code>ByteMatch</code> or <code>IPSet</code>. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRegionalRulePredicateListDetails) -> dict:
    out: dict = {}
    if "data_id" in value:
        out["DataId"] = value["data_id"]
    if "negated" in value:
        out["Negated"] = value["negated"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsWafRegionalRulePredicateListDetails:
    out: AwsWafRegionalRulePredicateListDetails = {}  # type: ignore[typeddict-item]
    if data.get("DataId") is not None:
        out["data_id"] = data["DataId"]
    if data.get("Negated") is not None:
        out["negated"] = data["Negated"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
