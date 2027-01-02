"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetTestGridProjectResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.test_grid_project


class GetTestGridProjectResult(TypedDict, closed=True):
    test_grid_project: NotRequired[
        "capo_device_farm.types.test_grid_project.TestGridProject"
    ]
    """<p>A <a>TestGridProject</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTestGridProjectResult:
    out: GetTestGridProjectResult = {}  # type: ignore[typeddict-item]
    if data.get("testGridProject") is not None:
        import capo_device_farm.types.test_grid_project

        out["test_grid_project"] = (
            capo_device_farm.types.test_grid_project._deserialize_aws_json_1_1(
                data["testGridProject"]
            )
        )
    return out
