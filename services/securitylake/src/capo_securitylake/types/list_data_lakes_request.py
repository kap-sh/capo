"""Generated from Smithy shape ``com.amazonaws.securitylake#ListDataLakesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.region_list


class ListDataLakesRequest(TypedDict, closed=True):
    regions: NotRequired["capo_securitylake.types.region_list.RegionList"]
    """<p>The list of Regions where Security Lake is enabled.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDataLakesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListDataLakesRequest:
    out: ListDataLakesRequest = {}  # type: ignore[typeddict-item]
    if data.get("regions") is not None:
        import capo_securitylake.types.region_list

        out["regions"] = capo_securitylake.types.region_list.deserialize_json(
            data["regions"]
        )
    return out
