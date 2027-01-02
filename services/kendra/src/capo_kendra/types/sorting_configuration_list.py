"""Generated from Smithy shape ``com.amazonaws.kendra#SortingConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.sorting_configuration

SortingConfigurationList: TypeAlias = list[
    "capo_kendra.types.sorting_configuration.SortingConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SortingConfigurationList) -> list:
    import capo_kendra.types.sorting_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.sorting_configuration._serialize_aws_json_1_1(item)
        )
    return out
