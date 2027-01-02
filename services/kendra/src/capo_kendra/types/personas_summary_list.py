"""Generated from Smithy shape ``com.amazonaws.kendra#PersonasSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.personas_summary

PersonasSummaryList: TypeAlias = list[
    "capo_kendra.types.personas_summary.PersonasSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PersonasSummaryList:
    import capo_kendra.types.personas_summary

    out: PersonasSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.personas_summary._deserialize_aws_json_1_1(item))
    return out
