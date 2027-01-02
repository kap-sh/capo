"""Generated from Smithy shape ``com.amazonaws.gamelift#UpdateGameSessionQueueInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.filter_configuration
    import capo_gamelift.types.game_session_queue_destination_list
    import capo_gamelift.types.game_session_queue_name_or_arn
    import capo_gamelift.types.log_delivery_destination_list
    import capo_gamelift.types.player_latency_policy_list
    import capo_gamelift.types.priority_configuration
    import capo_gamelift.types.queue_custom_event_data
    import capo_gamelift.types.queue_sns_arn_string_model
    import capo_gamelift.types.whole_number


class UpdateGameSessionQueueInput(TypedDict, closed=True):
    name: NotRequired[
        "capo_gamelift.types.game_session_queue_name_or_arn.GameSessionQueueNameOrArn"
    ]
    """<p>A descriptive label that is associated with game session queue. Queue names must be unique within each Region. You can use either the queue ID or ARN value. </p>"""
    timeout_in_seconds: NotRequired["capo_gamelift.types.whole_number.WholeNumber"]
    """<p>The maximum time, in seconds, that a new game session placement request remains in the queue. When a request exceeds this time, the game session placement changes to a <code>TIMED_OUT</code> status.</p> <note> <p>The minimum value is 10 and the maximum value is 600.</p> </note>"""
    player_latency_policies: NotRequired[
        "capo_gamelift.types.player_latency_policy_list.PlayerLatencyPolicyList"
    ]
    """<p>A set of policies that enforce a sliding cap on player latency when processing game sessions placement requests. Use multiple policies to gradually relax the cap over time if Amazon GameLift Servers can't make a placement. Policies are evaluated in order starting with the lowest maximum latency value. When updating policies, provide a complete collection of policies.</p>"""
    destinations: NotRequired[
        "capo_gamelift.types.game_session_queue_destination_list.GameSessionQueueDestinationList"
    ]
    """<p>A list of fleets and/or fleet aliases that can be used to fulfill game session placement requests in the queue. Destinations are identified by either a fleet ARN or a fleet alias ARN, and are listed in order of placement preference. When updating this list, provide a complete list of destinations.</p>"""
    filter_configuration: NotRequired[
        "capo_gamelift.types.filter_configuration.FilterConfiguration"
    ]
    """<p>A list of locations where a queue is allowed to place new game sessions. Locations are specified in the form of Amazon Web Services Region codes, such as <code>us-west-2</code>. If this parameter is not set, game sessions can be placed in any queue location. To remove an existing filter configuration, pass in an empty set.</p>"""
    priority_configuration: NotRequired[
        "capo_gamelift.types.priority_configuration.PriorityConfiguration"
    ]
    """<p>Custom settings to use when prioritizing destinations and locations for game session placements. This configuration replaces the default prioritization process. Priority types that are not explicitly named will be automatically applied at the end of the prioritization process. To remove an existing priority configuration, pass in an empty set.</p>"""
    custom_event_data: NotRequired[
        "capo_gamelift.types.queue_custom_event_data.QueueCustomEventData"
    ]
    """<p>Information to be added to all events that are related to this game session queue.</p>"""
    notification_target: NotRequired[
        "capo_gamelift.types.queue_sns_arn_string_model.QueueSnsArnStringModel"
    ]
    """<p>An SNS topic ARN that is set up to receive game session placement notifications. See <a href="https://docs.aws.amazon.com/gamelift/latest/developerguide/queue-notification.html"> Setting up notifications for game session placement</a>.</p>"""
    add_log_delivery_destinations: NotRequired[
        "capo_gamelift.types.log_delivery_destination_list.LogDeliveryDestinationList"
    ]
    """<p>Log delivery destinations to add to the queue's log configuration (<code>LogConfiguration</code>).</p>"""
    remove_log_delivery_destinations: NotRequired[
        "capo_gamelift.types.log_delivery_destination_list.LogDeliveryDestinationList"
    ]
    """<p>Log delivery destinations to remove from the queue's log configuration (<code>LogConfiguration</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateGameSessionQueueInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "timeout_in_seconds" in value:
        out["TimeoutInSeconds"] = value["timeout_in_seconds"]
    if "player_latency_policies" in value:
        import capo_gamelift.types.player_latency_policy_list

        out["PlayerLatencyPolicies"] = (
            capo_gamelift.types.player_latency_policy_list._serialize_aws_json_1_1(
                value["player_latency_policies"]
            )
        )
    if "destinations" in value:
        import capo_gamelift.types.game_session_queue_destination_list

        out["Destinations"] = (
            capo_gamelift.types.game_session_queue_destination_list._serialize_aws_json_1_1(
                value["destinations"]
            )
        )
    if "filter_configuration" in value:
        import capo_gamelift.types.filter_configuration

        out["FilterConfiguration"] = (
            capo_gamelift.types.filter_configuration._serialize_aws_json_1_1(
                value["filter_configuration"]
            )
        )
    if "priority_configuration" in value:
        import capo_gamelift.types.priority_configuration

        out["PriorityConfiguration"] = (
            capo_gamelift.types.priority_configuration._serialize_aws_json_1_1(
                value["priority_configuration"]
            )
        )
    if "custom_event_data" in value:
        out["CustomEventData"] = value["custom_event_data"]
    if "notification_target" in value:
        out["NotificationTarget"] = value["notification_target"]
    if "add_log_delivery_destinations" in value:
        import capo_gamelift.types.log_delivery_destination_list

        out["AddLogDeliveryDestinations"] = (
            capo_gamelift.types.log_delivery_destination_list._serialize_aws_json_1_1(
                value["add_log_delivery_destinations"]
            )
        )
    if "remove_log_delivery_destinations" in value:
        import capo_gamelift.types.log_delivery_destination_list

        out["RemoveLogDeliveryDestinations"] = (
            capo_gamelift.types.log_delivery_destination_list._serialize_aws_json_1_1(
                value["remove_log_delivery_destinations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateGameSessionQueueInput) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "timeout_in_seconds" in value:
        out["TimeoutInSeconds"] = value["timeout_in_seconds"]
    if "player_latency_policies" in value:
        import capo_gamelift.types.player_latency_policy_list

        out["PlayerLatencyPolicies"] = (
            capo_gamelift.types.player_latency_policy_list._serialize_cbor(
                value["player_latency_policies"]
            )
        )
    if "destinations" in value:
        import capo_gamelift.types.game_session_queue_destination_list

        out["Destinations"] = (
            capo_gamelift.types.game_session_queue_destination_list._serialize_cbor(
                value["destinations"]
            )
        )
    if "filter_configuration" in value:
        import capo_gamelift.types.filter_configuration

        out["FilterConfiguration"] = (
            capo_gamelift.types.filter_configuration._serialize_cbor(
                value["filter_configuration"]
            )
        )
    if "priority_configuration" in value:
        import capo_gamelift.types.priority_configuration

        out["PriorityConfiguration"] = (
            capo_gamelift.types.priority_configuration._serialize_cbor(
                value["priority_configuration"]
            )
        )
    if "custom_event_data" in value:
        out["CustomEventData"] = value["custom_event_data"]
    if "notification_target" in value:
        out["NotificationTarget"] = value["notification_target"]
    if "add_log_delivery_destinations" in value:
        import capo_gamelift.types.log_delivery_destination_list

        out["AddLogDeliveryDestinations"] = (
            capo_gamelift.types.log_delivery_destination_list._serialize_cbor(
                value["add_log_delivery_destinations"]
            )
        )
    if "remove_log_delivery_destinations" in value:
        import capo_gamelift.types.log_delivery_destination_list

        out["RemoveLogDeliveryDestinations"] = (
            capo_gamelift.types.log_delivery_destination_list._serialize_cbor(
                value["remove_log_delivery_destinations"]
            )
        )
    return out


def _redact_sensitive(value: UpdateGameSessionQueueInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "custom_event_data" in value:
        out["custom_event_data"] = "*** Sensitive Data Redacted ***"
    return out
