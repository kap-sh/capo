"""Generated from Smithy shape ``com.amazonaws.securitylake#ListDataLakesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.data_lake_resource_list


class ListDataLakesResponse(TypedDict, closed=True):
    data_lakes: NotRequired[
        "capo_securitylake.types.data_lake_resource_list.DataLakeResourceList"
    ]
    """<p>Retrieves the Security Lake configuration object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDataLakesResponse:
    out: ListDataLakesResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataLakes") is not None:
        import capo_securitylake.types.data_lake_resource_list

        out["data_lakes"] = (
            capo_securitylake.types.data_lake_resource_list._deserialize_json(
                data["dataLakes"]
            )
        )
    return out
