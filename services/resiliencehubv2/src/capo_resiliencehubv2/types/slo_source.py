"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#SloSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.entity_name
    import capo_resiliencehubv2.types.policy_value_source


class SloSource(TypedDict, closed=True):
    value: NotRequired["float"]
    """<p>The availability SLO percentage value.</p>"""
    policy_name: NotRequired["capo_resiliencehubv2.types.entity_name.EntityName"]
    source: NotRequired[
        "capo_resiliencehubv2.types.policy_value_source.PolicyValueSource"
    ]
    """<p>Indicates whether the value comes from the service's own account or a cross-account policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SloSource:
    out: SloSource = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    if data.get("policyName") is not None:
        out["policy_name"] = data["policyName"]
    if data.get("source") is not None:
        import capo_resiliencehubv2.types.policy_value_source

        out["source"] = (
            capo_resiliencehubv2.types.policy_value_source._deserialize_json(
                data["source"]
            )
        )
    return out
