"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleExportJobError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.non_empty_string


class AssetBundleExportJobError(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN of the resource whose processing caused an error.</p>"""
    type: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>The specific error type of the error that occurred.</p>"""
    message: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>A description of the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetBundleExportJobError:
    out: AssetBundleExportJobError = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
