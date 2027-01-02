"""Generated from Smithy shape ``com.amazonaws.gamelift#DescribeMatchmakingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.matchmaking_id_list


class DescribeMatchmakingInput(TypedDict, closed=True):
    ticket_ids: NotRequired["capo_gamelift.types.matchmaking_id_list.MatchmakingIdList"]
    """<p>A unique identifier for a matchmaking ticket. You can include up to 10 ID values. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeMatchmakingInput) -> dict:
    out: dict = {}
    if "ticket_ids" in value:
        import capo_gamelift.types.matchmaking_id_list

        out["TicketIds"] = (
            capo_gamelift.types.matchmaking_id_list._serialize_aws_json_1_1(
                value["ticket_ids"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeMatchmakingInput) -> dict:
    out: dict = {}
    if "ticket_ids" in value:
        import capo_gamelift.types.matchmaking_id_list

        out["TicketIds"] = capo_gamelift.types.matchmaking_id_list._serialize_cbor(
            value["ticket_ids"]
        )
    return out
