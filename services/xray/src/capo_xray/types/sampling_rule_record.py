"""Generated from Smithy shape ``com.amazonaws.xray#SamplingRuleRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.sampling_rule
    import capo_xray.types.timestamp


class SamplingRuleRecord(TypedDict, closed=True):
    sampling_rule: NotRequired["capo_xray.types.sampling_rule.SamplingRule"]
    """<p>The sampling rule.</p>"""
    created_at: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>When the rule was created.</p>"""
    modified_at: NotRequired["capo_xray.types.timestamp.Timestamp"]
    """<p>When the rule was last modified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SamplingRuleRecord:
    out: SamplingRuleRecord = {}  # type: ignore[typeddict-item]
    if data.get("SamplingRule") is not None:
        import capo_xray.types.sampling_rule

        out["sampling_rule"] = capo_xray.types.sampling_rule._deserialize_json(
            data["SamplingRule"]
        )
    if data.get("CreatedAt") is not None:
        import capo_xray.types.timestamp

        out["created_at"] = capo_xray.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("ModifiedAt") is not None:
        import capo_xray.types.timestamp

        out["modified_at"] = capo_xray.types.timestamp._deserialize_json(
            data["ModifiedAt"]
        )
    return out
