"""Generated from Smithy shape ``com.amazonaws.migrationhubconfig#HomeRegionControl``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhub_config.types.control_id
    import capo_migrationhub_config.types.home_region
    import capo_migrationhub_config.types.requested_time
    import capo_migrationhub_config.types.target


class HomeRegionControl(TypedDict, closed=True):
    control_id: NotRequired["capo_migrationhub_config.types.control_id.ControlId"]
    """<p>A unique identifier that's generated for each home region control. It's always a string that begins with "hrc-" followed by 12 lowercase letters and numbers.</p>"""
    home_region: NotRequired["capo_migrationhub_config.types.home_region.HomeRegion"]
    """<p>The AWS Region that's been set as home region. For example, "us-west-2" or "eu-central-1" are valid home regions.</p>"""
    target: NotRequired["capo_migrationhub_config.types.target.Target"]
    """<p>The target parameter specifies the identifier to which the home region is applied, which is always an <code>ACCOUNT</code>. It applies the home region to the current <code>ACCOUNT</code>.</p>"""
    requested_time: NotRequired[
        "capo_migrationhub_config.types.requested_time.RequestedTime"
    ]
    """<p>A timestamp representing the time when the customer called <code>CreateHomeregionControl</code> and set the home region for the account.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HomeRegionControl:
    out: HomeRegionControl = {}  # type: ignore[typeddict-item]
    if data.get("ControlId") is not None:
        out["control_id"] = data["ControlId"]
    if data.get("HomeRegion") is not None:
        out["home_region"] = data["HomeRegion"]
    if data.get("Target") is not None:
        import capo_migrationhub_config.types.target

        out["target"] = capo_migrationhub_config.types.target._deserialize_aws_json_1_1(
            data["Target"]
        )
    if data.get("RequestedTime") is not None:
        import capo_migrationhub_config.types.requested_time

        out["requested_time"] = (
            capo_migrationhub_config.types.requested_time._deserialize_aws_json_1_1(
                data["RequestedTime"]
            )
        )
    return out
