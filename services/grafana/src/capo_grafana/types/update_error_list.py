"""Generated from Smithy shape ``com.amazonaws.grafana#UpdateErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_grafana.types.update_error

UpdateErrorList: TypeAlias = list["capo_grafana.types.update_error.UpdateError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpdateErrorList:
    import capo_grafana.types.update_error

    out: UpdateErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_grafana.types.update_error._deserialize_json(item))
    return out
