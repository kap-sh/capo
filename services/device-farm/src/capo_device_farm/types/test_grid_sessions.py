"""Generated from Smithy shape ``com.amazonaws.devicefarm#TestGridSessions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_device_farm.types.test_grid_session

TestGridSessions: TypeAlias = list[
    "capo_device_farm.types.test_grid_session.TestGridSession"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TestGridSessions:
    import capo_device_farm.types.test_grid_session

    out: TestGridSessions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_device_farm.types.test_grid_session._deserialize_aws_json_1_1(item)
        )
    return out
