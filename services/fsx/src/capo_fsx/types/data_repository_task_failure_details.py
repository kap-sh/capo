"""Generated from Smithy shape ``com.amazonaws.fsx#DataRepositoryTaskFailureDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.error_message


class DataRepositoryTaskFailureDetails(TypedDict, closed=True):
    message: NotRequired["capo_fsx.types.error_message.ErrorMessage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DataRepositoryTaskFailureDetails:
    out: DataRepositoryTaskFailureDetails = {}  # type: ignore[typeddict-item]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
