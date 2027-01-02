"""Generated from Smithy shape ``com.amazonaws.wafregional#GeoMatchSetUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.change_action
    import capo_waf_regional.types.geo_match_constraint


class GeoMatchSetUpdate(TypedDict, closed=True):
    action: "capo_waf_regional.types.change_action.ChangeAction"
    """<p>Specifies whether to insert or delete a country with <a>UpdateGeoMatchSet</a>.</p>"""
    geo_match_constraint: (
        "capo_waf_regional.types.geo_match_constraint.GeoMatchConstraint"
    )
    """<p>The country from which web requests originate that you want AWS WAF to search for.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GeoMatchSetUpdate) -> dict:
    out: dict = {}
    import capo_waf_regional.types.change_action

    out["Action"] = capo_waf_regional.types.change_action._serialize_aws_json_1_1(
        value["action"]
    )
    import capo_waf_regional.types.geo_match_constraint

    out["GeoMatchConstraint"] = (
        capo_waf_regional.types.geo_match_constraint._serialize_aws_json_1_1(
            value["geo_match_constraint"]
        )
    )
    return out
