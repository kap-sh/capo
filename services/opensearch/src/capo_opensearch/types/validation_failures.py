"""Generated from Smithy shape ``com.amazonaws.opensearch#ValidationFailures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.validation_failure

ValidationFailures: TypeAlias = list[
    "capo_opensearch.types.validation_failure.ValidationFailure"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationFailures:
    import capo_opensearch.types.validation_failure

    out: ValidationFailures = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.validation_failure._deserialize_json(item))
    return out
