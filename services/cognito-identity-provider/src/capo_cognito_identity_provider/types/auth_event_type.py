"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AuthEventType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.challenge_response_list_type
    import capo_cognito_identity_provider.types.date_type
    import capo_cognito_identity_provider.types.event_context_data_type
    import capo_cognito_identity_provider.types.event_feedback_type
    import capo_cognito_identity_provider.types.event_response_type
    import capo_cognito_identity_provider.types.event_risk_type
    import capo_cognito_identity_provider.types.event_type
    import capo_cognito_identity_provider.types.string_type


class AuthEventType(TypedDict, closed=True):
    event_id: NotRequired["capo_cognito_identity_provider.types.string_type.StringType"]
    """<p>The event ID.</p>"""
    event_type: NotRequired["capo_cognito_identity_provider.types.event_type.EventType"]
    """<p>The type of authentication event.</p>"""
    creation_date: NotRequired[
        "capo_cognito_identity_provider.types.date_type.DateType"
    ]
    """<p>The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java <code>Date</code> object.</p>"""
    event_response: NotRequired[
        "capo_cognito_identity_provider.types.event_response_type.EventResponseType"
    ]
    """<p>The event response.</p>"""
    event_risk: NotRequired[
        "capo_cognito_identity_provider.types.event_risk_type.EventRiskType"
    ]
    """<p>The threat evaluation from your user pool about an event. Contains information about whether your user pool detected compromised credentials, whether the event triggered an automated response, and the level of risk.</p>"""
    challenge_responses: NotRequired[
        "capo_cognito_identity_provider.types.challenge_response_list_type.ChallengeResponseListType"
    ]
    """<p>A list of the challenges that the user was requested to answer, for example <code>Password</code>, and the result, for example <code>Success</code>.</p>"""
    event_context_data: NotRequired[
        "capo_cognito_identity_provider.types.event_context_data_type.EventContextDataType"
    ]
    """<p>The user context data captured at the time of an event request. This value provides additional information about the client from which event the request is received.</p>"""
    event_feedback: NotRequired[
        "capo_cognito_identity_provider.types.event_feedback_type.EventFeedbackType"
    ]
    """<p>The <code>UpdateAuthEventFeedback</code> or <code>AdminUpdateAuthEventFeedback</code> feedback that you or your user provided in response to the event. A value of <code>Valid</code> indicates that you disagreed with the level of risk that your user pool assigned, and evaluated a session to be valid, or likely safe. A value of <code>Invalid</code> indicates that you agreed with the user pool risk level and evaluated a session to be invalid, or likely malicious.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AuthEventType:
    out: AuthEventType = {}  # type: ignore[typeddict-item]
    if data.get("EventId") is not None:
        out["event_id"] = data["EventId"]
    if data.get("EventType") is not None:
        import capo_cognito_identity_provider.types.event_type

        out["event_type"] = (
            capo_cognito_identity_provider.types.event_type._deserialize_aws_json_1_1(
                data["EventType"]
            )
        )
    if data.get("CreationDate") is not None:
        import capo_cognito_identity_provider.types.date_type

        out["creation_date"] = (
            capo_cognito_identity_provider.types.date_type._deserialize_aws_json_1_1(
                data["CreationDate"]
            )
        )
    if data.get("EventResponse") is not None:
        import capo_cognito_identity_provider.types.event_response_type

        out["event_response"] = (
            capo_cognito_identity_provider.types.event_response_type._deserialize_aws_json_1_1(
                data["EventResponse"]
            )
        )
    if data.get("EventRisk") is not None:
        import capo_cognito_identity_provider.types.event_risk_type

        out["event_risk"] = (
            capo_cognito_identity_provider.types.event_risk_type._deserialize_aws_json_1_1(
                data["EventRisk"]
            )
        )
    if data.get("ChallengeResponses") is not None:
        import capo_cognito_identity_provider.types.challenge_response_list_type

        out["challenge_responses"] = (
            capo_cognito_identity_provider.types.challenge_response_list_type._deserialize_aws_json_1_1(
                data["ChallengeResponses"]
            )
        )
    if data.get("EventContextData") is not None:
        import capo_cognito_identity_provider.types.event_context_data_type

        out["event_context_data"] = (
            capo_cognito_identity_provider.types.event_context_data_type._deserialize_aws_json_1_1(
                data["EventContextData"]
            )
        )
    if data.get("EventFeedback") is not None:
        import capo_cognito_identity_provider.types.event_feedback_type

        out["event_feedback"] = (
            capo_cognito_identity_provider.types.event_feedback_type._deserialize_aws_json_1_1(
                data["EventFeedback"]
            )
        )
    return out
