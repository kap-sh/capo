"""Generated from Smithy shape ``com.amazonaws.xray#DeleteSamplingRuleResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.sampling_rule_record


class DeleteSamplingRuleResult(TypedDict, closed=True):
    sampling_rule_record: NotRequired[
        "capo_xray.types.sampling_rule_record.SamplingRuleRecord"
    ]
    """<p>The deleted rule definition and metadata.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteSamplingRuleResult:
    out: DeleteSamplingRuleResult = {}  # type: ignore[typeddict-item]
    if data.get("SamplingRuleRecord") is not None:
        import capo_xray.types.sampling_rule_record

        out["sampling_rule_record"] = (
            capo_xray.types.sampling_rule_record._deserialize_json(
                data["SamplingRuleRecord"]
            )
        )
    return out
