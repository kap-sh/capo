"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#IotSiteWiseSourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.iot_site_wise_source_configuration_filters


class IotSiteWiseSourceConfiguration(TypedDict, closed=True):
    filters: NotRequired[
        "capo_iottwinmaker.types.iot_site_wise_source_configuration_filters.IotSiteWiseSourceConfigurationFilters"
    ]
    """<p>The AWS IoT SiteWise soucre configuration filters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: IotSiteWiseSourceConfiguration) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_iottwinmaker.types.iot_site_wise_source_configuration_filters

        out["filters"] = (
            capo_iottwinmaker.types.iot_site_wise_source_configuration_filters._serialize_json(
                value["filters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> IotSiteWiseSourceConfiguration:
    out: IotSiteWiseSourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("filters") is not None:
        import capo_iottwinmaker.types.iot_site_wise_source_configuration_filters

        out["filters"] = (
            capo_iottwinmaker.types.iot_site_wise_source_configuration_filters._deserialize_json(
                data["filters"]
            )
        )
    return out
