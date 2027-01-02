"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityRulesetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.data_quality_ruleset_list_details

DataQualityRulesetList: TypeAlias = list[
    "capo_glue.types.data_quality_ruleset_list_details.DataQualityRulesetListDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataQualityRulesetList:
    import capo_glue.types.data_quality_ruleset_list_details

    out: DataQualityRulesetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.data_quality_ruleset_list_details._deserialize_aws_json_1_1(
                item
            )
        )
    return out
