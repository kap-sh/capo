"""Generated from Smithy shape ``com.amazonaws.wellarchitected#OrganizationalReportAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.account_id

OrganizationalReportAccountIdList: TypeAlias = list[
    "capo_wellarchitected.types.account_id.AccountId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationalReportAccountIdList) -> list:
    return list(value)


def _deserialize_json(data: list) -> OrganizationalReportAccountIdList:
    return [item for item in data if item is not None]
