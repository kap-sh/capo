"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ListCrlsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.crl_details


class ListCrlsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.</p>"""
    crls: NotRequired["capo_rolesanywhere.types.crl_details.CrlDetails"]
    """<p>A list of certificate revocation lists (CRL). </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCrlsResponse:
    out: ListCrlsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("crls") is not None:
        import capo_rolesanywhere.types.crl_details

        out["crls"] = capo_rolesanywhere.types.crl_details._deserialize_json(
            data["crls"]
        )
    return out
