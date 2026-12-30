"""Generated from Smithy shape ``com.amazonaws.lakeformation#RLSContributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.rls_contribution

RLSContributionList: TypeAlias = list[
    "capo_lakeformation.types.rls_contribution.RLSContribution"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RLSContributionList:
    import capo_lakeformation.types.rls_contribution

    out: RLSContributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.rls_contribution.deserialize_json(item))
    return out
