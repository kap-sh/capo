"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#AnalysisTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.analysis_type

AnalysisTypes: TypeAlias = list[
    "capo_codeguru_reviewer.types.analysis_type.AnalysisType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AnalysisTypes) -> list:
    import capo_codeguru_reviewer.types.analysis_type

    out: list = []
    for item in value:
        out.append(capo_codeguru_reviewer.types.analysis_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AnalysisTypes:
    import capo_codeguru_reviewer.types.analysis_type

    out: AnalysisTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codeguru_reviewer.types.analysis_type._deserialize_json(item))
    return out
