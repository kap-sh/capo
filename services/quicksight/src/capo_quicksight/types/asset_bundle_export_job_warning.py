"""Generated from Smithy shape ``com.amazonaws.quicksight#AssetBundleExportJobWarning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.non_empty_string


class AssetBundleExportJobWarning(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The ARN of the resource whose processing caused a warning.</p>"""
    message: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>A description of the warning.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetBundleExportJobWarning:
    out: AssetBundleExportJobWarning = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
