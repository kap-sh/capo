"""Generated from Smithy shape ``com.amazonaws.detective#MembershipDatasourcesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.membership_datasources

MembershipDatasourcesList: TypeAlias = list[
    "capo_detective.types.membership_datasources.MembershipDatasources"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MembershipDatasourcesList:
    import capo_detective.types.membership_datasources

    out: MembershipDatasourcesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_detective.types.membership_datasources._deserialize_json(item))
    return out
