"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgenticPersonaConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_error_list
    import capo_workspaces.types.agentic_persona_configuration_list


class BatchGetAgenticPersonaConfigurationResult(TypedDict, closed=True):
    agentic_persona_configurations: "capo_workspaces.types.agentic_persona_configuration_list.AgenticPersonaConfigurationList"
    """<p>The agentic persona configurations.</p>"""
    errors: "capo_workspaces.types.agentic_persona_configuration_error_list.AgenticPersonaConfigurationErrorList"
    """<p>The identifiers that the service couldn't return, with the reason for each.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchGetAgenticPersonaConfigurationResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_persona_configuration_list

    out["AgenticPersonaConfigurations"] = (
        capo_workspaces.types.agentic_persona_configuration_list.serialize_aws_json_1_1(
            value["agentic_persona_configurations"]
        )
    )
    import capo_workspaces.types.agentic_persona_configuration_error_list

    out["Errors"] = (
        capo_workspaces.types.agentic_persona_configuration_error_list.serialize_aws_json_1_1(
            value["errors"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchGetAgenticPersonaConfigurationResult:
    out: BatchGetAgenticPersonaConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticPersonaConfigurations") is not None:
        import capo_workspaces.types.agentic_persona_configuration_list

        out["agentic_persona_configurations"] = (
            capo_workspaces.types.agentic_persona_configuration_list.deserialize_aws_json_1_1(
                data["AgenticPersonaConfigurations"]
            )
        )
    else:
        out["agentic_persona_configurations"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agentic_persona_configuration_error_list

        out["errors"] = (
            capo_workspaces.types.agentic_persona_configuration_error_list.deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetAgenticPersonaConfigurationResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_persona_configuration_list

    out["AgenticPersonaConfigurations"] = (
        capo_workspaces.types.agentic_persona_configuration_list.serialize_cbor(
            value["agentic_persona_configurations"]
        )
    )
    import capo_workspaces.types.agentic_persona_configuration_error_list

    out["Errors"] = (
        capo_workspaces.types.agentic_persona_configuration_error_list.serialize_cbor(
            value["errors"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetAgenticPersonaConfigurationResult:
    out: BatchGetAgenticPersonaConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticPersonaConfigurations") is not None:
        import capo_workspaces.types.agentic_persona_configuration_list

        out["agentic_persona_configurations"] = (
            capo_workspaces.types.agentic_persona_configuration_list.deserialize_cbor(
                data["AgenticPersonaConfigurations"]
            )
        )
    else:
        out["agentic_persona_configurations"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agentic_persona_configuration_error_list

        out["errors"] = (
            capo_workspaces.types.agentic_persona_configuration_error_list.deserialize_cbor(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out
