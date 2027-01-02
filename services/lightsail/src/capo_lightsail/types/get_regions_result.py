"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRegionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.region_list


class GetRegionsResult(TypedDict, closed=True):
    regions: NotRequired["capo_lightsail.types.region_list.RegionList"]
    """<p>An array of key-value pairs containing information about your get regions request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRegionsResult:
    out: GetRegionsResult = {}  # type: ignore[typeddict-item]
    if data.get("regions") is not None:
        import capo_lightsail.types.region_list

        out["regions"] = capo_lightsail.types.region_list._deserialize_aws_json_1_1(
            data["regions"]
        )
    return out
