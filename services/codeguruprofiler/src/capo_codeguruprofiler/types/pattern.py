"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#Pattern``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.percentage
    import capo_codeguruprofiler.types.strings
    import capo_codeguruprofiler.types.target_frames


class Pattern(TypedDict, closed=True):
    id: NotRequired["str"]
    """<p>The universally unique identifier (UUID) of this pattern.</p>"""
    name: NotRequired["str"]
    """<p>The name for this pattern.</p>"""
    description: NotRequired["str"]
    """<p>The description of the recommendation. This explains a potential inefficiency in a profiled application.</p>"""
    resolution_steps: NotRequired["str"]
    """<p> A string that contains the steps recommended to address the potential inefficiency. </p>"""
    target_frames: NotRequired["capo_codeguruprofiler.types.target_frames.TargetFrames"]
    """<p>A list of frame names that were searched during the analysis that generated a recommendation.</p>"""
    threshold_percent: "capo_codeguruprofiler.types.percentage.Percentage"
    """<p> The percentage of time an application spends in one method that triggers a recommendation. The percentage of time is the same as the percentage of the total gathered sample counts during analysis. </p>"""
    counters_to_aggregate: NotRequired["capo_codeguruprofiler.types.strings.Strings"]
    """<p> A list of the different counters used to determine if there is a match. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Pattern:
    out: Pattern = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("resolutionSteps") is not None:
        out["resolution_steps"] = data["resolutionSteps"]
    if data.get("targetFrames") is not None:
        import capo_codeguruprofiler.types.target_frames

        out["target_frames"] = (
            capo_codeguruprofiler.types.target_frames._deserialize_json(
                data["targetFrames"]
            )
        )
    if data.get("thresholdPercent") is not None:
        out["threshold_percent"] = float(data["thresholdPercent"])
    else:
        out["threshold_percent"] = 0
    if data.get("countersToAggregate") is not None:
        import capo_codeguruprofiler.types.strings

        out["counters_to_aggregate"] = (
            capo_codeguruprofiler.types.strings._deserialize_json(
                data["countersToAggregate"]
            )
        )
    return out
