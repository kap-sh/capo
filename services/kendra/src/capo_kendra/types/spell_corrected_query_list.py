"""Generated from Smithy shape ``com.amazonaws.kendra#SpellCorrectedQueryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.spell_corrected_query

SpellCorrectedQueryList: TypeAlias = list[
    "capo_kendra.types.spell_corrected_query.SpellCorrectedQuery"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SpellCorrectedQueryList:
    import capo_kendra.types.spell_corrected_query

    out: SpellCorrectedQueryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.spell_corrected_query._deserialize_aws_json_1_1(item)
        )
    return out
