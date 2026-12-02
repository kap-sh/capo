"""Generated from Smithy shape ``com.amazonaws.lakeformation#AccessContributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lakeformation.types.access_contribution

AccessContributionList: TypeAlias = list[
    "capo_lakeformation.types.access_contribution.AccessContribution"
]


# --- restJson1 ser/de ---
def serialize_json(value: AccessContributionList) -> list:
    import capo_lakeformation.types.access_contribution

    out: list = []
    for item in value:
        out.append(capo_lakeformation.types.access_contribution.serialize_json(item))
    return out


def deserialize_json(data: list) -> AccessContributionList:
    import capo_lakeformation.types.access_contribution

    out: AccessContributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lakeformation.types.access_contribution.deserialize_json(item))
    return out
