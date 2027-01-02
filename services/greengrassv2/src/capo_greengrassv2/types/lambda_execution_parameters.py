"""Generated from Smithy shape ``com.amazonaws.greengrassv2#LambdaExecutionParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_greengrassv2.types.lambda_environment_variables
    import capo_greengrassv2.types.lambda_event_source_list
    import capo_greengrassv2.types.lambda_exec_args_list
    import capo_greengrassv2.types.lambda_input_payload_encoding_type
    import capo_greengrassv2.types.lambda_linux_process_params
    import capo_greengrassv2.types.optional_boolean
    import capo_greengrassv2.types.optional_integer


class LambdaExecutionParameters(TypedDict, closed=True):
    event_sources: NotRequired[
        "capo_greengrassv2.types.lambda_event_source_list.LambdaEventSourceList"
    ]
    """<p>The list of event sources to which to subscribe to receive work messages. The Lambda function runs when it receives a message from an event source. You can subscribe this function to local publish/subscribe messages and Amazon Web Services IoT Core MQTT messages.</p>"""
    max_queue_size: NotRequired[
        "capo_greengrassv2.types.optional_integer.OptionalInteger"
    ]
    """<p>The maximum size of the message queue for the Lambda function component. The IoT Greengrass core stores messages in a FIFO (first-in-first-out) queue until it can run the Lambda function to consume each message.</p>"""
    max_instances_count: NotRequired[
        "capo_greengrassv2.types.optional_integer.OptionalInteger"
    ]
    """<p>The maximum number of instances that a non-pinned Lambda function can run at the same time.</p>"""
    max_idle_time_in_seconds: NotRequired[
        "capo_greengrassv2.types.optional_integer.OptionalInteger"
    ]
    """<p>The maximum amount of time in seconds that a non-pinned Lambda function can idle before the IoT Greengrass Core software stops its process.</p>"""
    timeout_in_seconds: NotRequired[
        "capo_greengrassv2.types.optional_integer.OptionalInteger"
    ]
    """<p>The maximum amount of time in seconds that the Lambda function can process a work item.</p>"""
    status_timeout_in_seconds: NotRequired[
        "capo_greengrassv2.types.optional_integer.OptionalInteger"
    ]
    """<p>The interval in seconds at which a pinned (also known as long-lived) Lambda function component sends status updates to the Lambda manager component.</p>"""
    pinned: NotRequired["capo_greengrassv2.types.optional_boolean.OptionalBoolean"]
    """<p>Whether or not the Lambda function is pinned, or long-lived.</p> <ul> <li> <p>A pinned Lambda function starts when IoT Greengrass starts and keeps running in its own container.</p> </li> <li> <p>A non-pinned Lambda function starts only when it receives a work item and exists after it idles for <code>maxIdleTimeInSeconds</code>. If the function has multiple work items, the IoT Greengrass Core software creates multiple instances of the function.</p> </li> </ul> <p>Default: <code>true</code> </p>"""
    input_payload_encoding_type: NotRequired[
        "capo_greengrassv2.types.lambda_input_payload_encoding_type.LambdaInputPayloadEncodingType"
    ]
    """<p>The encoding type that the Lambda function supports.</p> <p>Default: <code>json</code> </p>"""
    exec_args: NotRequired[
        "capo_greengrassv2.types.lambda_exec_args_list.LambdaExecArgsList"
    ]
    """<p>The list of arguments to pass to the Lambda function when it runs.</p>"""
    environment_variables: NotRequired[
        "capo_greengrassv2.types.lambda_environment_variables.LambdaEnvironmentVariables"
    ]
    """<p>The map of environment variables that are available to the Lambda function when it runs.</p>"""
    linux_process_params: NotRequired[
        "capo_greengrassv2.types.lambda_linux_process_params.LambdaLinuxProcessParams"
    ]
    """<p>The parameters for the Linux process that contains the Lambda function.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaExecutionParameters) -> dict:
    out: dict = {}
    if "event_sources" in value:
        import capo_greengrassv2.types.lambda_event_source_list

        out["eventSources"] = (
            capo_greengrassv2.types.lambda_event_source_list._serialize_json(
                value["event_sources"]
            )
        )
    if "max_queue_size" in value:
        out["maxQueueSize"] = value["max_queue_size"]
    if "max_instances_count" in value:
        out["maxInstancesCount"] = value["max_instances_count"]
    if "max_idle_time_in_seconds" in value:
        out["maxIdleTimeInSeconds"] = value["max_idle_time_in_seconds"]
    if "timeout_in_seconds" in value:
        out["timeoutInSeconds"] = value["timeout_in_seconds"]
    if "status_timeout_in_seconds" in value:
        out["statusTimeoutInSeconds"] = value["status_timeout_in_seconds"]
    if "pinned" in value:
        out["pinned"] = value["pinned"]
    if "input_payload_encoding_type" in value:
        import capo_greengrassv2.types.lambda_input_payload_encoding_type

        out["inputPayloadEncodingType"] = (
            capo_greengrassv2.types.lambda_input_payload_encoding_type._serialize_json(
                value["input_payload_encoding_type"]
            )
        )
    if "exec_args" in value:
        import capo_greengrassv2.types.lambda_exec_args_list

        out["execArgs"] = capo_greengrassv2.types.lambda_exec_args_list._serialize_json(
            value["exec_args"]
        )
    if "environment_variables" in value:
        import capo_greengrassv2.types.lambda_environment_variables

        out["environmentVariables"] = (
            capo_greengrassv2.types.lambda_environment_variables._serialize_json(
                value["environment_variables"]
            )
        )
    if "linux_process_params" in value:
        import capo_greengrassv2.types.lambda_linux_process_params

        out["linuxProcessParams"] = (
            capo_greengrassv2.types.lambda_linux_process_params._serialize_json(
                value["linux_process_params"]
            )
        )
    return out
