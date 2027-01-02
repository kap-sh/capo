"""Generated from Smithy shape ``com.amazonaws.detective#ListDatasourcePackagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.datasource_package_ingest_details
    import capo_detective.types.pagination_token


class ListDatasourcePackagesResponse(TypedDict, closed=True):
    datasource_packages: NotRequired[
        "capo_detective.types.datasource_package_ingest_details.DatasourcePackageIngestDetails"
    ]
    """<p>Details on the data source packages active in the behavior graph.</p>"""
    next_token: NotRequired["capo_detective.types.pagination_token.PaginationToken"]
    """<p>For requests to get the next page of results, the pagination token that was returned with the previous set of results. The initial request does not include a pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDatasourcePackagesResponse:
    out: ListDatasourcePackagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("DatasourcePackages") is not None:
        import capo_detective.types.datasource_package_ingest_details

        out["datasource_packages"] = (
            capo_detective.types.datasource_package_ingest_details._deserialize_json(
                data["DatasourcePackages"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
