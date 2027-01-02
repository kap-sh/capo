"""Generated from Smithy shape ``com.amazonaws.datazone#RuleSummaries``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.rule_summary

RuleSummaries: TypeAlias = list["capo_datazone.types.rule_summary.RuleSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RuleSummaries:
    import capo_datazone.types.rule_summary

    out: RuleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.rule_summary._deserialize_json(item))
    return out


def _redact_sensitive(value: RuleSummaries) -> list[Any]:
    import capo_datazone.types.rule_summary

    return [capo_datazone.types.rule_summary._redact_sensitive(item) for item in value]
