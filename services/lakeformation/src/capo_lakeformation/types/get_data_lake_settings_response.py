"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetDataLakeSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.data_lake_settings


class GetDataLakeSettingsResponse(TypedDict, closed=True):
    data_lake_settings: NotRequired[
        "capo_lakeformation.types.data_lake_settings.DataLakeSettings"
    ]
    """<p>A structure representing a list of Lake Formation principals designated as data lake administrators.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataLakeSettingsResponse:
    out: GetDataLakeSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DataLakeSettings") is not None:
        import capo_lakeformation.types.data_lake_settings

        out["data_lake_settings"] = (
            capo_lakeformation.types.data_lake_settings._deserialize_json(
                data["DataLakeSettings"]
            )
        )
    return out
