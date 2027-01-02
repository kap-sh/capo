"""Generated from Smithy shape ``com.amazonaws.migrationhubconfig#CreateHomeRegionControlResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhub_config.types.home_region_control


class CreateHomeRegionControlResult(TypedDict, closed=True):
    home_region_control: NotRequired[
        "capo_migrationhub_config.types.home_region_control.HomeRegionControl"
    ]
    """<p>This object is the <code>HomeRegionControl</code> object that's returned by a successful call to <code>CreateHomeRegionControl</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateHomeRegionControlResult:
    out: CreateHomeRegionControlResult = {}  # type: ignore[typeddict-item]
    if data.get("HomeRegionControl") is not None:
        import capo_migrationhub_config.types.home_region_control

        out["home_region_control"] = (
            capo_migrationhub_config.types.home_region_control._deserialize_aws_json_1_1(
                data["HomeRegionControl"]
            )
        )
    return out
