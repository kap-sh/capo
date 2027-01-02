"""Generated from Smithy shape ``com.amazonaws.directconnect#Interconnects``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.interconnect_list
    import capo_direct_connect.types.pagination_token


class Interconnects(TypedDict, closed=True):
    interconnects: NotRequired[
        "capo_direct_connect.types.interconnect_list.InterconnectList"
    ]
    """<p>The interconnects.</p>"""
    next_token: NotRequired[
        "capo_direct_connect.types.pagination_token.PaginationToken"
    ]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Interconnects:
    out: Interconnects = {}  # type: ignore[typeddict-item]
    if data.get("interconnects") is not None:
        import capo_direct_connect.types.interconnect_list

        out["interconnects"] = (
            capo_direct_connect.types.interconnect_list._deserialize_aws_json_1_1(
                data["interconnects"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Interconnects:
    out: Interconnects = {}  # type: ignore[typeddict-item]
    if data.get("interconnects") is not None:
        import capo_direct_connect.types.interconnect_list

        out["interconnects"] = (
            capo_direct_connect.types.interconnect_list._deserialize_cbor(
                data["interconnects"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
