"""Generated from Smithy shape ``com.amazonaws.greengrassv2#GetConnectivityInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.connectivity_info_list
    import capo_greengrassv2.types.string


class GetConnectivityInfoResponse(TypedDict, closed=True):
    connectivity_info: NotRequired[
        "capo_greengrassv2.types.connectivity_info_list.connectivityInfoList"
    ]
    """<p>The connectivity information for the core device.</p>"""
    message: NotRequired["capo_greengrassv2.types.string.String"]
    """<p>A message about the connectivity information request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectivityInfoResponse:
    out: GetConnectivityInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectivityInfo") is not None:
        import capo_greengrassv2.types.connectivity_info_list

        out["connectivity_info"] = (
            capo_greengrassv2.types.connectivity_info_list._deserialize_json(
                data["ConnectivityInfo"]
            )
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
