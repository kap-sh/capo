"""Generated from Smithy shape ``com.amazonaws.emr#PersistentAppUITypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.persistent_app_ui_type

PersistentAppUITypeList: TypeAlias = list[
    "capo_emr.types.persistent_app_ui_type.PersistentAppUIType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PersistentAppUITypeList:
    import capo_emr.types.persistent_app_ui_type

    out: PersistentAppUITypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_emr.types.persistent_app_ui_type._deserialize_aws_json_1_1(item)
        )
    return out
