"""Generated from Smithy shape ``com.amazonaws.lambdaweb#RevisionErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda_web.types.revision_error

RevisionErrors: TypeAlias = list["capo_lambda_web.types.revision_error.RevisionError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RevisionErrors:
    import capo_lambda_web.types.revision_error

    out: RevisionErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda_web.types.revision_error._deserialize_json(item))
    return out
