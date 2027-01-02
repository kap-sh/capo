"""Generated from Smithy shape ``com.amazonaws.gamelift#MatchmakingTicketList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.matchmaking_ticket

MatchmakingTicketList: TypeAlias = list[
    "capo_gamelift.types.matchmaking_ticket.MatchmakingTicket"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> MatchmakingTicketList:
    import capo_gamelift.types.matchmaking_ticket

    out: MatchmakingTicketList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.matchmaking_ticket._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> MatchmakingTicketList:
    import capo_gamelift.types.matchmaking_ticket

    out: MatchmakingTicketList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_gamelift.types.matchmaking_ticket._deserialize_cbor(item))
    return out


def _redact_sensitive(value: MatchmakingTicketList) -> list[Any]:
    import capo_gamelift.types.matchmaking_ticket

    return [
        capo_gamelift.types.matchmaking_ticket._redact_sensitive(item) for item in value
    ]
