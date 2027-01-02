"""Generated from Smithy shape ``com.amazonaws.odb#DbIormConfigList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.db_iorm_config

DbIormConfigList: TypeAlias = list["capo_odb.types.db_iorm_config.DbIormConfig"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DbIormConfigList:
    import capo_odb.types.db_iorm_config

    out: DbIormConfigList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_odb.types.db_iorm_config._deserialize_aws_json_1_0(item))
    return out
