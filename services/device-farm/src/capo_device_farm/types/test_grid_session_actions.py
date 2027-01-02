"""Generated from Smithy shape ``com.amazonaws.devicefarm#TestGridSessionActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.test_grid_session_action

TestGridSessionActions: TypeAlias = list[
    "capo_device_farm.types.test_grid_session_action.TestGridSessionAction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TestGridSessionActions:
    import capo_device_farm.types.test_grid_session_action

    out: TestGridSessionActions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.test_grid_session_action._deserialize_aws_json_1_1(
                item
            )
        )
    return out
