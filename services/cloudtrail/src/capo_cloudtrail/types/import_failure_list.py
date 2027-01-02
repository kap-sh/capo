"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ImportFailureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudtrail.types.import_failure_list_item

ImportFailureList: TypeAlias = list[
    "capo_cloudtrail.types.import_failure_list_item.ImportFailureListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ImportFailureList:
    import capo_cloudtrail.types.import_failure_list_item

    out: ImportFailureList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudtrail.types.import_failure_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
