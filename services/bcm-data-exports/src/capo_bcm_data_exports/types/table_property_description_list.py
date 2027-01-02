"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#TablePropertyDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.table_property_description

TablePropertyDescriptionList: TypeAlias = list[
    "capo_bcm_data_exports.types.table_property_description.TablePropertyDescription"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TablePropertyDescriptionList:
    import capo_bcm_data_exports.types.table_property_description

    out: TablePropertyDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bcm_data_exports.types.table_property_description._deserialize_aws_json_1_1(
                item
            )
        )
    return out
