"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScanConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_configuration_list
    import capo_inspector2.types.next_token


class ListCisScanConfigurationsResponse(TypedDict, closed=True):
    scan_configurations: NotRequired[
        "capo_inspector2.types.cis_scan_configuration_list.CisScanConfigurationList"
    ]
    """<p>The CIS scan configuration scan configurations.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>The pagination token from a previous request that's used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCisScanConfigurationsResponse:
    out: ListCisScanConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("scanConfigurations") is not None:
        import capo_inspector2.types.cis_scan_configuration_list

        out["scan_configurations"] = (
            capo_inspector2.types.cis_scan_configuration_list._deserialize_json(
                data["scanConfigurations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
