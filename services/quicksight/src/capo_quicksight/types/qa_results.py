"""Generated from Smithy shape ``com.amazonaws.quicksight#QAResults``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.qa_result

QAResults: TypeAlias = list["capo_quicksight.types.qa_result.QAResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> QAResults:
    import capo_quicksight.types.qa_result

    out: QAResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.qa_result._deserialize_json(item))
    return out


def _redact_sensitive(value: QAResults) -> list[Any]:
    import capo_quicksight.types.qa_result

    return [capo_quicksight.types.qa_result._redact_sensitive(item) for item in value]
