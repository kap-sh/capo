"""Generated from Smithy shape ``com.amazonaws.outposts#ListSitesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.city_list
    import capo_outposts.types.country_code_list
    import capo_outposts.types.max_results1000
    import capo_outposts.types.state_or_region_list
    import capo_outposts.types.token


class ListSitesInput(TypedDict, closed=True):
    next_token: NotRequired["capo_outposts.types.token.Token"]
    max_results: NotRequired["capo_outposts.types.max_results1000.MaxResults1000"]
    operating_address_country_code_filter: NotRequired[
        "capo_outposts.types.country_code_list.CountryCodeList"
    ]
    """<p>Filters the results by country code.</p>"""
    operating_address_state_or_region_filter: NotRequired[
        "capo_outposts.types.state_or_region_list.StateOrRegionList"
    ]
    """<p>Filters the results by state or region.</p>"""
    operating_address_city_filter: NotRequired["capo_outposts.types.city_list.CityList"]
    """<p>Filters the results by city.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSitesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSitesInput:
    out: ListSitesInput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("OperatingAddressCountryCodeFilter") is not None:
        import capo_outposts.types.country_code_list

        out["operating_address_country_code_filter"] = (
            capo_outposts.types.country_code_list.deserialize_json(
                data["OperatingAddressCountryCodeFilter"]
            )
        )
    if data.get("OperatingAddressStateOrRegionFilter") is not None:
        import capo_outposts.types.state_or_region_list

        out["operating_address_state_or_region_filter"] = (
            capo_outposts.types.state_or_region_list.deserialize_json(
                data["OperatingAddressStateOrRegionFilter"]
            )
        )
    if data.get("OperatingAddressCityFilter") is not None:
        import capo_outposts.types.city_list

        out["operating_address_city_filter"] = (
            capo_outposts.types.city_list.deserialize_json(
                data["OperatingAddressCityFilter"]
            )
        )
    return out
