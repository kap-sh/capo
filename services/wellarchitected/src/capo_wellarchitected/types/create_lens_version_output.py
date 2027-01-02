"""Generated from Smithy shape ``com.amazonaws.wellarchitected#CreateLensVersionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.lens_version


class CreateLensVersionOutput(TypedDict, closed=True):
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    lens_version: NotRequired["capo_wellarchitected.types.lens_version.LensVersion"]
    """<p>The version of the lens.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateLensVersionOutput:
    out: CreateLensVersionOutput = {}  # type: ignore[typeddict-item]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("LensVersion") is not None:
        out["lens_version"] = data["LensVersion"]
    return out
