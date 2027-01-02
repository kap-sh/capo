"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#GetArchiveRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_accessanalyzer.errors import DeserializationError

if TYPE_CHECKING:
    import capo_accessanalyzer.types.archive_rule_summary


class GetArchiveRuleResponse(TypedDict, closed=True):
    archive_rule: "capo_accessanalyzer.types.archive_rule_summary.ArchiveRuleSummary"


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetArchiveRuleResponse:
    out: GetArchiveRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("archiveRule") is not None:
        import capo_accessanalyzer.types.archive_rule_summary

        out["archive_rule"] = (
            capo_accessanalyzer.types.archive_rule_summary._deserialize_json(
                data["archiveRule"]
            )
        )
    else:
        raise DeserializationError("GetArchiveRuleResponse.archive_rule required")
    return out
