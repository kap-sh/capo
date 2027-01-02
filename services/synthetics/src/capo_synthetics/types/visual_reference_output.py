"""Generated from Smithy shape ``com.amazonaws.synthetics#VisualReferenceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.base_screenshots
    import capo_synthetics.types.browser_type
    import capo_synthetics.types.string


class VisualReferenceOutput(TypedDict, closed=True):
    base_screenshots: NotRequired[
        "capo_synthetics.types.base_screenshots.BaseScreenshots"
    ]
    """<p>An array of screenshots that are used as the baseline for comparisons during visual monitoring.</p>"""
    base_canary_run_id: NotRequired["capo_synthetics.types.string.String"]
    """<p>The ID of the canary run that produced the baseline screenshots that are used for visual monitoring comparisons by this canary.</p>"""
    browser_type: NotRequired["capo_synthetics.types.browser_type.BrowserType"]
    """<p>The browser type associated with this visual reference.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VisualReferenceOutput:
    out: VisualReferenceOutput = {}  # type: ignore[typeddict-item]
    if data.get("BaseScreenshots") is not None:
        import capo_synthetics.types.base_screenshots

        out["base_screenshots"] = (
            capo_synthetics.types.base_screenshots._deserialize_json(
                data["BaseScreenshots"]
            )
        )
    if data.get("BaseCanaryRunId") is not None:
        out["base_canary_run_id"] = data["BaseCanaryRunId"]
    if data.get("BrowserType") is not None:
        import capo_synthetics.types.browser_type

        out["browser_type"] = capo_synthetics.types.browser_type._deserialize_json(
            data["BrowserType"]
        )
    return out
