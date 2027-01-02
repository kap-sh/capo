"""Generated from Smithy shape ``com.amazonaws.opensearch#EnvironmentInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.availability_zone_info_list


class EnvironmentInfo(TypedDict, closed=True):
    availability_zone_information: NotRequired[
        "capo_opensearch.types.availability_zone_info_list.AvailabilityZoneInfoList"
    ]
    """<p> A list of <code>AvailabilityZoneInfo</code> for the domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnvironmentInfo:
    out: EnvironmentInfo = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityZoneInformation") is not None:
        import capo_opensearch.types.availability_zone_info_list

        out["availability_zone_information"] = (
            capo_opensearch.types.availability_zone_info_list._deserialize_json(
                data["AvailabilityZoneInformation"]
            )
        )
    return out
