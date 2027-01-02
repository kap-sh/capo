"""Generated from Smithy shape ``com.amazonaws.iot#ConnectivityFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.fleet_indexing_api_list


class ConnectivityFilter(TypedDict, closed=True):
    include_socket_information: NotRequired[
        "capo_iot.types.fleet_indexing_api_list.FleetIndexingApiList"
    ]
    """<p>A list of fleet indexing APIs for which to enable socket information retrieval. Currently, the only supported value is <code>GET_THING_CONNECTIVITY_DATA</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectivityFilter) -> dict:
    out: dict = {}
    if "include_socket_information" in value:
        import capo_iot.types.fleet_indexing_api_list

        out["includeSocketInformation"] = (
            capo_iot.types.fleet_indexing_api_list._serialize_json(
                value["include_socket_information"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ConnectivityFilter:
    out: ConnectivityFilter = {}  # type: ignore[typeddict-item]
    if data.get("includeSocketInformation") is not None:
        import capo_iot.types.fleet_indexing_api_list

        out["include_socket_information"] = (
            capo_iot.types.fleet_indexing_api_list._deserialize_json(
                data["includeSocketInformation"]
            )
        )
    return out
