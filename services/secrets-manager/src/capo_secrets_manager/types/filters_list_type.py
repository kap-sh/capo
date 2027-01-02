"""Generated from Smithy shape ``com.amazonaws.secretsmanager#FiltersListType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_secrets_manager.types.filter

FiltersListType: TypeAlias = list["capo_secrets_manager.types.filter.Filter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FiltersListType) -> list:
    import capo_secrets_manager.types.filter

    out: list = []
    for item in value:
        out.append(capo_secrets_manager.types.filter._serialize_aws_json_1_1(item))
    return out
