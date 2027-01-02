"""Generated from Smithy shape ``com.amazonaws.lakeformation#AccessContributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.access_contribution

AccessContributionList: TypeAlias = list[
    "capo_lakeformation.types.access_contribution.AccessContribution"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccessContributionList:
    import capo_lakeformation.types.access_contribution

    out: AccessContributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.access_contribution._deserialize_json(item))
    return out
