"""Generated from Smithy shape ``com.amazonaws.ssmquicksetup#StatusSummariesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_quicksetup.types.status_summary

StatusSummariesList: TypeAlias = list[
    "capo_ssm_quicksetup.types.status_summary.StatusSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StatusSummariesList:
    import capo_ssm_quicksetup.types.status_summary

    out: StatusSummariesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm_quicksetup.types.status_summary._deserialize_json(item))
    return out
