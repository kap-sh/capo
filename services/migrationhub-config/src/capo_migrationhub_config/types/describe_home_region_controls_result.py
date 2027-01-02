"""Generated from Smithy shape ``com.amazonaws.migrationhubconfig#DescribeHomeRegionControlsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhub_config.types.home_region_controls
    import capo_migrationhub_config.types.token


class DescribeHomeRegionControlsResult(TypedDict, closed=True):
    home_region_controls: NotRequired[
        "capo_migrationhub_config.types.home_region_controls.HomeRegionControls"
    ]
    """<p>An array that contains your <code>HomeRegionControl</code> objects.</p>"""
    next_token: NotRequired["capo_migrationhub_config.types.token.Token"]
    """<p>If a <code>NextToken</code> was returned by a previous call, more results are available. To retrieve the next page of results, make the call again using the returned token in <code>NextToken</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHomeRegionControlsResult:
    out: DescribeHomeRegionControlsResult = {}  # type: ignore[typeddict-item]
    if data.get("HomeRegionControls") is not None:
        import capo_migrationhub_config.types.home_region_controls

        out["home_region_controls"] = (
            capo_migrationhub_config.types.home_region_controls._deserialize_aws_json_1_1(
                data["HomeRegionControls"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
