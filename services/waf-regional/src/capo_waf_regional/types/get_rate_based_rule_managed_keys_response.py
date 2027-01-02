"""Generated from Smithy shape ``com.amazonaws.wafregional#GetRateBasedRuleManagedKeysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.managed_keys
    import capo_waf_regional.types.next_marker


class GetRateBasedRuleManagedKeysResponse(TypedDict, closed=True):
    managed_keys: NotRequired["capo_waf_regional.types.managed_keys.ManagedKeys"]
    """<p>An array of IP addresses that currently are blocked by the specified <a>RateBasedRule</a>. </p>"""
    next_marker: NotRequired["capo_waf_regional.types.next_marker.NextMarker"]
    """<p>A null value and not currently used.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRateBasedRuleManagedKeysResponse:
    out: GetRateBasedRuleManagedKeysResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedKeys") is not None:
        import capo_waf_regional.types.managed_keys

        out["managed_keys"] = (
            capo_waf_regional.types.managed_keys._deserialize_aws_json_1_1(
                data["ManagedKeys"]
            )
        )
    if data.get("NextMarker") is not None:
        out["next_marker"] = data["NextMarker"]
    return out
