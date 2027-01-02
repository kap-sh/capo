"""Generated from Smithy shape ``com.amazonaws.fsx#CreateDataRepositoryTaskResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.data_repository_task


class CreateDataRepositoryTaskResponse(TypedDict, closed=True):
    data_repository_task: NotRequired[
        "capo_fsx.types.data_repository_task.DataRepositoryTask"
    ]
    """<p>The description of the data repository task that you just created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDataRepositoryTaskResponse:
    out: CreateDataRepositoryTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataRepositoryTask") is not None:
        import capo_fsx.types.data_repository_task

        out["data_repository_task"] = (
            capo_fsx.types.data_repository_task._deserialize_aws_json_1_1(
                data["DataRepositoryTask"]
            )
        )
    return out
