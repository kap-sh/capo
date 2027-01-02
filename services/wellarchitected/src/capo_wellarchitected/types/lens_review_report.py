"""Generated from Smithy shape ``com.amazonaws.wellarchitected#LensReviewReport``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.base64_string
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_arn


class LensReviewReport(TypedDict, closed=True):
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    base64_string: NotRequired["capo_wellarchitected.types.base64_string.Base64String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LensReviewReport:
    out: LensReviewReport = {}  # type: ignore[typeddict-item]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("Base64String") is not None:
        out["base64_string"] = data["Base64String"]
    return out
