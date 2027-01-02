"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ModifyRuleOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.rules


class ModifyRuleOutput(TypedDict, closed=True):
    rules: NotRequired["capo_elastic_load_balancing_v2.types.rules.Rules"]
    """<p>Information about the modified rule.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ModifyRuleOutput:
    out: ModifyRuleOutput = {}  # type: ignore[typeddict-item]
    child_rules = el.find("Rules")
    if child_rules is not None:
        import capo_elastic_load_balancing_v2.types.rules

        out["rules"] = capo_elastic_load_balancing_v2.types.rules._deserialize_query(
            child_rules
        )
    return out
