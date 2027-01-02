"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetBatchImportJobsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_import_list
    import capo_frauddetector.types.string


class GetBatchImportJobsResult(TypedDict, closed=True):
    batch_imports: NotRequired[
        "capo_frauddetector.types.batch_import_list.BatchImportList"
    ]
    """<p>An array containing the details of each batch import job.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next token for the subsequent resquest.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetBatchImportJobsResult:
    out: GetBatchImportJobsResult = {}  # type: ignore[typeddict-item]
    if data.get("batchImports") is not None:
        import capo_frauddetector.types.batch_import_list

        out["batch_imports"] = (
            capo_frauddetector.types.batch_import_list._deserialize_aws_json_1_1(
                data["batchImports"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
