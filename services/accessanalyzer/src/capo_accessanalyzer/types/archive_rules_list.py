"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#ArchiveRulesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.archive_rule_summary

ArchiveRulesList: TypeAlias = list[
    "capo_accessanalyzer.types.archive_rule_summary.ArchiveRuleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ArchiveRulesList:
    import capo_accessanalyzer.types.archive_rule_summary

    out: ArchiveRulesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.archive_rule_summary._deserialize_json(item)
        )
    return out
