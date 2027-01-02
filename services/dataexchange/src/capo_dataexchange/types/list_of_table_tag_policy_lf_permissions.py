"""Generated from Smithy shape ``com.amazonaws.dataexchange#ListOfTableTagPolicyLFPermissions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dataexchange.types.table_tag_policy_lf_permission

ListOfTableTagPolicyLFPermissions: TypeAlias = list[
    "capo_dataexchange.types.table_tag_policy_lf_permission.TableTagPolicyLFPermission"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ListOfTableTagPolicyLFPermissions) -> list:
    return list(value)


def _deserialize_json(data: list) -> ListOfTableTagPolicyLFPermissions:
    return [item for item in data if item is not None]
