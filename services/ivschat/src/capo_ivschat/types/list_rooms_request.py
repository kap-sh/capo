"""Generated from Smithy shape ``com.amazonaws.ivschat#ListRoomsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivschat.types.lambda_arn
    import capo_ivschat.types.logging_configuration_identifier
    import capo_ivschat.types.max_room_results
    import capo_ivschat.types.pagination_token
    import capo_ivschat.types.room_name


class ListRoomsRequest(TypedDict, closed=True):
    name: NotRequired["capo_ivschat.types.room_name.RoomName"]
    """<p>Filters the list to match the specified room name.</p>"""
    next_token: NotRequired["capo_ivschat.types.pagination_token.PaginationToken"]
    """<p>The first room to retrieve. This is used for pagination; see the <code>nextToken</code> response field.</p>"""
    max_results: NotRequired["capo_ivschat.types.max_room_results.MaxRoomResults"]
    """<p>Maximum number of rooms to return. Default: 50.</p>"""
    message_review_handler_uri: NotRequired["capo_ivschat.types.lambda_arn.LambdaArn"]
    """<p>Filters the list to match the specified message review handler URI.</p>"""
    logging_configuration_identifier: NotRequired[
        "capo_ivschat.types.logging_configuration_identifier.LoggingConfigurationIdentifier"
    ]
    """<p>Logging-configuration identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListRoomsRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "message_review_handler_uri" in value:
        out["messageReviewHandlerUri"] = value["message_review_handler_uri"]
    if "logging_configuration_identifier" in value:
        out["loggingConfigurationIdentifier"] = value[
            "logging_configuration_identifier"
        ]
    return out
