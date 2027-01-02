"""Generated from Smithy shape ``com.amazonaws.xray#UpdateSamplingRuleResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.sampling_rule_record


class UpdateSamplingRuleResult(TypedDict, closed=True):
    sampling_rule_record: NotRequired[
        "capo_xray.types.sampling_rule_record.SamplingRuleRecord"
    ]
    """<p>The updated rule definition and metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateSamplingRuleResult:
    out: UpdateSamplingRuleResult = {}  # type: ignore[typeddict-item]
    if data.get("SamplingRuleRecord") is not None:
        import capo_xray.types.sampling_rule_record

        out["sampling_rule_record"] = (
            capo_xray.types.sampling_rule_record._deserialize_json(
                data["SamplingRuleRecord"]
            )
        )
    return out
