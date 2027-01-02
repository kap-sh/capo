"""Generated from Smithy shape ``com.amazonaws.devicefarm#ScheduleRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_name
    import capo_device_farm.types.device_selection_configuration
    import capo_device_farm.types.execution_configuration
    import capo_device_farm.types.name
    import capo_device_farm.types.schedule_run_configuration
    import capo_device_farm.types.schedule_run_test


class ScheduleRunRequest(TypedDict, closed=True):
    project_arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    """<p>The ARN of the project for the run to be scheduled.</p>"""
    app_arn: NotRequired[
        "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The ARN of an application package to run tests against, created with <a>CreateUpload</a>. See <a>ListUploads</a>.</p>"""
    device_pool_arn: NotRequired[
        "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    ]
    """<p>The ARN of the device pool for the run to be scheduled.</p>"""
    device_selection_configuration: NotRequired[
        "capo_device_farm.types.device_selection_configuration.DeviceSelectionConfiguration"
    ]
    """<p>The filter criteria used to dynamically select a set of devices for a test run and the maximum number of devices to be included in the run.</p> <p>Either <b> <code>devicePoolArn</code> </b> or <b> <code>deviceSelectionConfiguration</code> </b> is required in a request.</p> <note> <p>If the filters select devices by attribute and do not include a <code>DEVICE_TYPE</code> filter, only physical devices are selected. If the filters select devices by ARN, the run uses the devices you list.</p> </note>"""
    name: NotRequired["capo_device_farm.types.name.Name"]
    """<p>The name for the run to be scheduled.</p>"""
    test: "capo_device_farm.types.schedule_run_test.ScheduleRunTest"
    """<p>Information about the test for the run to be scheduled.</p>"""
    configuration: NotRequired[
        "capo_device_farm.types.schedule_run_configuration.ScheduleRunConfiguration"
    ]
    """<p>Information about the settings for the run to be scheduled.</p>"""
    execution_configuration: NotRequired[
        "capo_device_farm.types.execution_configuration.ExecutionConfiguration"
    ]
    """<p>Specifies configuration information about a test run, such as the execution timeout (in minutes).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScheduleRunRequest) -> dict:
    out: dict = {}
    out["projectArn"] = value["project_arn"]
    if "app_arn" in value:
        out["appArn"] = value["app_arn"]
    if "device_pool_arn" in value:
        out["devicePoolArn"] = value["device_pool_arn"]
    if "device_selection_configuration" in value:
        import capo_device_farm.types.device_selection_configuration

        out["deviceSelectionConfiguration"] = (
            capo_device_farm.types.device_selection_configuration._serialize_aws_json_1_1(
                value["device_selection_configuration"]
            )
        )
    if "name" in value:
        out["name"] = value["name"]
    import capo_device_farm.types.schedule_run_test

    out["test"] = capo_device_farm.types.schedule_run_test._serialize_aws_json_1_1(
        value["test"]
    )
    if "configuration" in value:
        import capo_device_farm.types.schedule_run_configuration

        out["configuration"] = (
            capo_device_farm.types.schedule_run_configuration._serialize_aws_json_1_1(
                value["configuration"]
            )
        )
    if "execution_configuration" in value:
        import capo_device_farm.types.execution_configuration

        out["executionConfiguration"] = (
            capo_device_farm.types.execution_configuration._serialize_aws_json_1_1(
                value["execution_configuration"]
            )
        )
    return out
