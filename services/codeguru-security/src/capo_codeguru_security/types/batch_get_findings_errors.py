"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#BatchGetFindingsErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_security.types.batch_get_findings_error

BatchGetFindingsErrors: TypeAlias = list[
    "capo_codeguru_security.types.batch_get_findings_error.BatchGetFindingsError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchGetFindingsErrors:
    import capo_codeguru_security.types.batch_get_findings_error

    out: BatchGetFindingsErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguru_security.types.batch_get_findings_error._deserialize_json(
                item
            )
        )
    return out
