"""Generated from Smithy shape ``com.amazonaws.securityagent#IntegratedRepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.integrated_repository

IntegratedRepositoryList: TypeAlias = list[
    "capo_securityagent.types.integrated_repository.IntegratedRepository"
]


# --- restJson1 ser/de ---
def _serialize_json(value: IntegratedRepositoryList) -> list:
    import capo_securityagent.types.integrated_repository

    out: list = []
    for item in value:
        out.append(capo_securityagent.types.integrated_repository._serialize_json(item))
    return out


def _deserialize_json(data: list) -> IntegratedRepositoryList:
    import capo_securityagent.types.integrated_repository

    out: IntegratedRepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.integrated_repository._deserialize_json(item)
        )
    return out
