"""Generated from Smithy shape ``com.amazonaws.wellarchitected#GetLensVersionDifferenceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wellarchitected.types.lens_alias
    import capo_wellarchitected.types.lens_arn
    import capo_wellarchitected.types.lens_version
    import capo_wellarchitected.types.version_differences


class GetLensVersionDifferenceOutput(TypedDict, closed=True):
    lens_alias: NotRequired["capo_wellarchitected.types.lens_alias.LensAlias"]
    lens_arn: NotRequired["capo_wellarchitected.types.lens_arn.LensArn"]
    """<p>The ARN for the lens.</p>"""
    base_lens_version: NotRequired[
        "capo_wellarchitected.types.lens_version.LensVersion"
    ]
    """<p>The base version of the lens.</p>"""
    target_lens_version: NotRequired[
        "capo_wellarchitected.types.lens_version.LensVersion"
    ]
    """<p>The target lens version for the lens.</p>"""
    latest_lens_version: NotRequired[
        "capo_wellarchitected.types.lens_version.LensVersion"
    ]
    """<p>The latest version of the lens.</p>"""
    version_differences: NotRequired[
        "capo_wellarchitected.types.version_differences.VersionDifferences"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLensVersionDifferenceOutput:
    out: GetLensVersionDifferenceOutput = {}  # type: ignore[typeddict-item]
    if data.get("LensAlias") is not None:
        out["lens_alias"] = data["LensAlias"]
    if data.get("LensArn") is not None:
        out["lens_arn"] = data["LensArn"]
    if data.get("BaseLensVersion") is not None:
        out["base_lens_version"] = data["BaseLensVersion"]
    if data.get("TargetLensVersion") is not None:
        out["target_lens_version"] = data["TargetLensVersion"]
    if data.get("LatestLensVersion") is not None:
        out["latest_lens_version"] = data["LatestLensVersion"]
    if data.get("VersionDifferences") is not None:
        import capo_wellarchitected.types.version_differences

        out["version_differences"] = (
            capo_wellarchitected.types.version_differences._deserialize_json(
                data["VersionDifferences"]
            )
        )
    return out
