"""Generated from Smithy shape ``com.amazonaws.migrationhubconfig#GetHomeRegionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhub_config.types.home_region


class GetHomeRegionResult(TypedDict, closed=True):
    home_region: NotRequired["capo_migrationhub_config.types.home_region.HomeRegion"]
    """<p>The name of the home region of the calling account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetHomeRegionResult:
    out: GetHomeRegionResult = {}  # type: ignore[typeddict-item]
    if data.get("HomeRegion") is not None:
        out["home_region"] = data["HomeRegion"]
    return out
