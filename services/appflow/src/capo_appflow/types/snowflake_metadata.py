"""Generated from Smithy shape ``com.amazonaws.appflow#SnowflakeMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.region_list


class SnowflakeMetadata(TypedDict, closed=True):
    supported_regions: NotRequired["capo_appflow.types.region_list.RegionList"]
    """<p> Specifies the supported Amazon Web Services Regions when using Snowflake. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SnowflakeMetadata:
    out: SnowflakeMetadata = {}  # type: ignore[typeddict-item]
    if data.get("supportedRegions") is not None:
        import capo_appflow.types.region_list

        out["supported_regions"] = capo_appflow.types.region_list._deserialize_json(
            data["supportedRegions"]
        )
    return out
