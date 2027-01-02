"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#InvokeConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.event_bus_v2_parameters
    import capo_eventbridgev2.types.http_parameters
    import capo_eventbridgev2.types.kinesis_parameters
    import capo_eventbridgev2.types.lambda_parameters
    import capo_eventbridgev2.types.msk_parameters
    import capo_eventbridgev2.types.role_arn
    import capo_eventbridgev2.types.sns_parameters
    import capo_eventbridgev2.types.sqs_parameters
    import capo_eventbridgev2.types.step_functions_parameters
    import capo_eventbridgev2.types.target_resource_arn
    import capo_eventbridgev2.types.universal_target_parameters


class InvokeConfiguration(TypedDict, closed=True):
    role_arn: "capo_eventbridgev2.types.role_arn.RoleArn"
    """<p>IAM role the service assumes to invoke the target. Must belong to the calling account.</p>"""
    lambda_parameters: NotRequired[
        "capo_eventbridgev2.types.lambda_parameters.LambdaParameters"
    ]
    """<p>Lambda invocation parameters for subscribers. Values are forwarded to the Lambda Invoke API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.qualifier %}").</p>"""
    sqs_parameters: NotRequired["capo_eventbridgev2.types.sqs_parameters.SqsParameters"]
    """<p>SQS invocation parameters for subscribers. Values are forwarded to the SQS SendMessageBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}").</p>"""
    sns_parameters: NotRequired["capo_eventbridgev2.types.sns_parameters.SnsParameters"]
    """<p>SNS invocation parameters for subscribers. Values are forwarded to the SNS PublishBatch API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.groupId %}").</p>"""
    kinesis_parameters: NotRequired[
        "capo_eventbridgev2.types.kinesis_parameters.KinesisParameters"
    ]
    """<p>Kinesis Data Streams invocation parameters for subscribers. Values are forwarded to the Kinesis PutRecords API. All scalar values accept a literal or a JSONata expression (e.g. "{% $events.Data.partitionKey %}").</p>"""
    step_functions_parameters: NotRequired[
        "capo_eventbridgev2.types.step_functions_parameters.StepFunctionsParameters"
    ]
    """<p>Step Functions invocation parameters for subscribers. Values are forwarded to the Step Functions StartExecution or StartSyncExecution API. Every string member accepts a literal or a JSONata expression (e.g. "{% $events.Data.executionName %}").</p>"""
    http_parameters: NotRequired[
        "capo_eventbridgev2.types.http_parameters.HttpParameters"
    ]
    """<p>HTTP invocation parameters for subscribers (API Gateway / API Destination). Values are forwarded to the HTTP endpoint.</p>"""
    universal_target_parameters: NotRequired[
        "capo_eventbridgev2.types.universal_target_parameters.UniversalTargetParameters"
    ]
    """<p>Parameters for USI (Universal Service Integration) targets. Used when TargetArn is in the format arn:aws:events:::aws-sdk:{service}:{apiAction}</p>"""
    event_bus_v2_parameters: NotRequired[
        "capo_eventbridgev2.types.event_bus_v2_parameters.EventBusV2Parameters"
    ]
    """<p>Parameters for forwarding events to another EventBridge event bus.</p>"""
    msk_parameters: NotRequired["capo_eventbridgev2.types.msk_parameters.MskParameters"]
    """<p>MSK (Apache Kafka) invocation parameters for subscribers targeting an Amazon MSK cluster.</p>"""
    target_arn: "capo_eventbridgev2.types.target_resource_arn.TargetResourceArn"
    """<p>ARN of the target a subscriber invokes. The resource grammar is service-neutral because target services use different separators and the USI form omits region and account.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InvokeConfiguration) -> dict:
    out: dict = {}
    out["RoleArn"] = value["role_arn"]
    if "lambda_parameters" in value:
        import capo_eventbridgev2.types.lambda_parameters

        out["LambdaParameters"] = (
            capo_eventbridgev2.types.lambda_parameters._serialize_cbor(
                value["lambda_parameters"]
            )
        )
    if "sqs_parameters" in value:
        import capo_eventbridgev2.types.sqs_parameters

        out["SqsParameters"] = capo_eventbridgev2.types.sqs_parameters._serialize_cbor(
            value["sqs_parameters"]
        )
    if "sns_parameters" in value:
        import capo_eventbridgev2.types.sns_parameters

        out["SnsParameters"] = capo_eventbridgev2.types.sns_parameters._serialize_cbor(
            value["sns_parameters"]
        )
    if "kinesis_parameters" in value:
        import capo_eventbridgev2.types.kinesis_parameters

        out["KinesisParameters"] = (
            capo_eventbridgev2.types.kinesis_parameters._serialize_cbor(
                value["kinesis_parameters"]
            )
        )
    if "step_functions_parameters" in value:
        import capo_eventbridgev2.types.step_functions_parameters

        out["StepFunctionsParameters"] = (
            capo_eventbridgev2.types.step_functions_parameters._serialize_cbor(
                value["step_functions_parameters"]
            )
        )
    if "http_parameters" in value:
        import capo_eventbridgev2.types.http_parameters

        out["HttpParameters"] = (
            capo_eventbridgev2.types.http_parameters._serialize_cbor(
                value["http_parameters"]
            )
        )
    if "universal_target_parameters" in value:
        import capo_eventbridgev2.types.universal_target_parameters

        out["UniversalTargetParameters"] = (
            capo_eventbridgev2.types.universal_target_parameters._serialize_cbor(
                value["universal_target_parameters"]
            )
        )
    if "event_bus_v2_parameters" in value:
        import capo_eventbridgev2.types.event_bus_v2_parameters

        out["EventBusV2Parameters"] = (
            capo_eventbridgev2.types.event_bus_v2_parameters._serialize_cbor(
                value["event_bus_v2_parameters"]
            )
        )
    if "msk_parameters" in value:
        import capo_eventbridgev2.types.msk_parameters

        out["MskParameters"] = capo_eventbridgev2.types.msk_parameters._serialize_cbor(
            value["msk_parameters"]
        )
    out["TargetArn"] = value["target_arn"]
    return out


def _deserialize_cbor(data: dict) -> InvokeConfiguration:
    out: InvokeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    else:
        out["role_arn"] = ""
    if data.get("LambdaParameters") is not None:
        import capo_eventbridgev2.types.lambda_parameters

        out["lambda_parameters"] = (
            capo_eventbridgev2.types.lambda_parameters._deserialize_cbor(
                data["LambdaParameters"]
            )
        )
    if data.get("SqsParameters") is not None:
        import capo_eventbridgev2.types.sqs_parameters

        out["sqs_parameters"] = (
            capo_eventbridgev2.types.sqs_parameters._deserialize_cbor(
                data["SqsParameters"]
            )
        )
    if data.get("SnsParameters") is not None:
        import capo_eventbridgev2.types.sns_parameters

        out["sns_parameters"] = (
            capo_eventbridgev2.types.sns_parameters._deserialize_cbor(
                data["SnsParameters"]
            )
        )
    if data.get("KinesisParameters") is not None:
        import capo_eventbridgev2.types.kinesis_parameters

        out["kinesis_parameters"] = (
            capo_eventbridgev2.types.kinesis_parameters._deserialize_cbor(
                data["KinesisParameters"]
            )
        )
    if data.get("StepFunctionsParameters") is not None:
        import capo_eventbridgev2.types.step_functions_parameters

        out["step_functions_parameters"] = (
            capo_eventbridgev2.types.step_functions_parameters._deserialize_cbor(
                data["StepFunctionsParameters"]
            )
        )
    if data.get("HttpParameters") is not None:
        import capo_eventbridgev2.types.http_parameters

        out["http_parameters"] = (
            capo_eventbridgev2.types.http_parameters._deserialize_cbor(
                data["HttpParameters"]
            )
        )
    if data.get("UniversalTargetParameters") is not None:
        import capo_eventbridgev2.types.universal_target_parameters

        out["universal_target_parameters"] = (
            capo_eventbridgev2.types.universal_target_parameters._deserialize_cbor(
                data["UniversalTargetParameters"]
            )
        )
    if data.get("EventBusV2Parameters") is not None:
        import capo_eventbridgev2.types.event_bus_v2_parameters

        out["event_bus_v2_parameters"] = (
            capo_eventbridgev2.types.event_bus_v2_parameters._deserialize_cbor(
                data["EventBusV2Parameters"]
            )
        )
    if data.get("MskParameters") is not None:
        import capo_eventbridgev2.types.msk_parameters

        out["msk_parameters"] = (
            capo_eventbridgev2.types.msk_parameters._deserialize_cbor(
                data["MskParameters"]
            )
        )
    if data.get("TargetArn") is not None:
        out["target_arn"] = data["TargetArn"]
    else:
        out["target_arn"] = ""
    return out


def _redact_sensitive(value: InvokeConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "lambda_parameters" in value:
        out["lambda_parameters"] = "*** Sensitive Data Redacted ***"
    if "sqs_parameters" in value:
        out["sqs_parameters"] = "*** Sensitive Data Redacted ***"
    if "sns_parameters" in value:
        out["sns_parameters"] = "*** Sensitive Data Redacted ***"
    if "kinesis_parameters" in value:
        out["kinesis_parameters"] = "*** Sensitive Data Redacted ***"
    if "step_functions_parameters" in value:
        out["step_functions_parameters"] = "*** Sensitive Data Redacted ***"
    if "http_parameters" in value:
        out["http_parameters"] = "*** Sensitive Data Redacted ***"
    if "universal_target_parameters" in value:
        out["universal_target_parameters"] = "*** Sensitive Data Redacted ***"
    if "event_bus_v2_parameters" in value:
        out["event_bus_v2_parameters"] = "*** Sensitive Data Redacted ***"
    if "msk_parameters" in value:
        out["msk_parameters"] = "*** Sensitive Data Redacted ***"
    return out
