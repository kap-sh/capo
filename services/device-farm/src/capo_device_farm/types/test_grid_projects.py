"""Generated from Smithy shape ``com.amazonaws.devicefarm#TestGridProjects``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.test_grid_project

TestGridProjects: TypeAlias = list[
    "capo_device_farm.types.test_grid_project.TestGridProject"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TestGridProjects:
    import capo_device_farm.types.test_grid_project

    out: TestGridProjects = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.test_grid_project._deserialize_aws_json_1_1(item)
        )
    return out
