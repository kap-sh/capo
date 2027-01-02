"""Generated from Smithy shape ``com.amazonaws.xray#GetSamplingRulesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.sampling_rule_record_list
    import capo_xray.types.string


class GetSamplingRulesResult(TypedDict, closed=True):
    sampling_rule_records: NotRequired[
        "capo_xray.types.sampling_rule_record_list.SamplingRuleRecordList"
    ]
    """<p>Rule definitions and metadata.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSamplingRulesResult:
    out: GetSamplingRulesResult = {}  # type: ignore[typeddict-item]
    if data.get("SamplingRuleRecords") is not None:
        import capo_xray.types.sampling_rule_record_list

        out["sampling_rule_records"] = (
            capo_xray.types.sampling_rule_record_list._deserialize_json(
                data["SamplingRuleRecords"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
