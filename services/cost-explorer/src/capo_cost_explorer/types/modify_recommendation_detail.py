"""Generated from Smithy shape ``com.amazonaws.costexplorer#ModifyRecommendationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.target_instances_list


class ModifyRecommendationDetail(TypedDict, closed=True):
    target_instances: NotRequired[
        "capo_cost_explorer.types.target_instances_list.TargetInstancesList"
    ]
    """<p>Determines whether this instance type is the Amazon Web Services default recommendation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModifyRecommendationDetail:
    out: ModifyRecommendationDetail = {}  # type: ignore[typeddict-item]
    if data.get("TargetInstances") is not None:
        import capo_cost_explorer.types.target_instances_list

        out["target_instances"] = (
            capo_cost_explorer.types.target_instances_list._deserialize_aws_json_1_1(
                data["TargetInstances"]
            )
        )
    return out
