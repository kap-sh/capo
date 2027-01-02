"""Generated from Smithy shape ``com.amazonaws.rtbfabric#FlowModule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.activation_percentage
    import capo_rtbfabric.types.configuration_values
    import capo_rtbfabric.types.failure_mode
    import capo_rtbfabric.types.module_name
    import capo_rtbfabric.types.module_version_arn
    import capo_rtbfabric.types.selected_action_list


class FlowModule(TypedDict, closed=True):
    name: "capo_rtbfabric.types.module_name.ModuleName"
    """<p>The module's name, unique within the flow.</p>"""
    module_version_arn: "capo_rtbfabric.types.module_version_arn.ModuleVersionArn"
    """<p>The version to attach. It must be ACTIVE and available to you (see ListAvailableModuleVersions). You can keep a version that's already in the link's flows after it's deprecated, but you can't give it a higher share of traffic.</p>"""
    selected_actions: NotRequired[
        "capo_rtbfabric.types.selected_action_list.SelectedActionList"
    ]
    """<p>The capabilities to turn on, chosen from the version's <code>configurableActions</code>. If the version exposes one, it's the default. If the version exposes more than one, this field is required. If it exposes none, omit this field.</p>"""
    failure_mode: NotRequired["capo_rtbfabric.types.failure_mode.FailureMode"]
    """<p>Specifies what happens when the module fails – when its call fails or times out, or when an express module's dataset is stale. The default is OPEN.</p>"""
    activation_percentage: NotRequired[
        "capo_rtbfabric.types.activation_percentage.ActivationPercentage"
    ]
    """<p>The percentage of the flow's requests that the module runs on. The flow skips the module on the rest of the requests. The default is 100.</p>"""
    configuration_values: NotRequired[
        "capo_rtbfabric.types.configuration_values.ConfigurationValues"
    ]
    """<p>RTB Fabric validates the value against the version's <code>configurationSchema</code> and rejects a value that fails with ValidationException. Omit it when the schema is empty or fully defaulted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FlowModule) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["moduleVersionArn"] = value["module_version_arn"]
    if "selected_actions" in value:
        import capo_rtbfabric.types.selected_action_list

        out["selectedActions"] = (
            capo_rtbfabric.types.selected_action_list._serialize_json(
                value["selected_actions"]
            )
        )
    if "failure_mode" in value:
        import capo_rtbfabric.types.failure_mode

        out["failureMode"] = capo_rtbfabric.types.failure_mode._serialize_json(
            value["failure_mode"]
        )
    if "activation_percentage" in value:
        out["activationPercentage"] = (
            "NaN"
            if value["activation_percentage"] != value["activation_percentage"]
            else "Infinity"
            if value["activation_percentage"] == float("inf")
            else "-Infinity"
            if value["activation_percentage"] == float("-inf")
            else value["activation_percentage"]
        )
    if "configuration_values" in value:
        out["configurationValues"] = value["configuration_values"]
    return out


def _deserialize_json(data: dict) -> FlowModule:
    out: FlowModule = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("moduleVersionArn") is not None:
        out["module_version_arn"] = data["moduleVersionArn"]
    else:
        out["module_version_arn"] = ""
    if data.get("selectedActions") is not None:
        import capo_rtbfabric.types.selected_action_list

        out["selected_actions"] = (
            capo_rtbfabric.types.selected_action_list._deserialize_json(
                data["selectedActions"]
            )
        )
    if data.get("failureMode") is not None:
        import capo_rtbfabric.types.failure_mode

        out["failure_mode"] = capo_rtbfabric.types.failure_mode._deserialize_json(
            data["failureMode"]
        )
    if data.get("activationPercentage") is not None:
        out["activation_percentage"] = float(data["activationPercentage"])
    if data.get("configurationValues") is not None:
        out["configuration_values"] = data["configurationValues"]
    return out
