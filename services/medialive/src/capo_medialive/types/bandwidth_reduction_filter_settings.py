"""Generated from Smithy shape ``com.amazonaws.medialive#BandwidthReductionFilterSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.bandwidth_reduction_filter_strength
    import capo_medialive.types.bandwidth_reduction_post_filter_sharpening


class BandwidthReductionFilterSettings(TypedDict, closed=True):
    post_filter_sharpening: NotRequired[
        "capo_medialive.types.bandwidth_reduction_post_filter_sharpening.BandwidthReductionPostFilterSharpening"
    ]
    """Configures the sharpening control, which is available when the bandwidth reduction filter is enabled. This control sharpens edges and contours, which produces a specific artistic effect that you might want. We recommend that you test each of the values (including DISABLED) to observe the sharpening effect on the content."""
    strength: NotRequired[
        "capo_medialive.types.bandwidth_reduction_filter_strength.BandwidthReductionFilterStrength"
    ]
    """Enables the bandwidth reduction filter. The filter strengths range from 1 to 4. We recommend that you always enable this filter and use AUTO, to let MediaLive apply the optimum filtering for the context."""


# --- restJson1 ser/de ---
def _serialize_json(value: BandwidthReductionFilterSettings) -> dict:
    out: dict = {}
    if "post_filter_sharpening" in value:
        import capo_medialive.types.bandwidth_reduction_post_filter_sharpening

        out["postFilterSharpening"] = (
            capo_medialive.types.bandwidth_reduction_post_filter_sharpening._serialize_json(
                value["post_filter_sharpening"]
            )
        )
    if "strength" in value:
        import capo_medialive.types.bandwidth_reduction_filter_strength

        out["strength"] = (
            capo_medialive.types.bandwidth_reduction_filter_strength._serialize_json(
                value["strength"]
            )
        )
    return out


def _deserialize_json(data: dict) -> BandwidthReductionFilterSettings:
    out: BandwidthReductionFilterSettings = {}  # type: ignore[typeddict-item]
    if data.get("postFilterSharpening") is not None:
        import capo_medialive.types.bandwidth_reduction_post_filter_sharpening

        out["post_filter_sharpening"] = (
            capo_medialive.types.bandwidth_reduction_post_filter_sharpening._deserialize_json(
                data["postFilterSharpening"]
            )
        )
    if data.get("strength") is not None:
        import capo_medialive.types.bandwidth_reduction_filter_strength

        out["strength"] = (
            capo_medialive.types.bandwidth_reduction_filter_strength._deserialize_json(
                data["strength"]
            )
        )
    return out
