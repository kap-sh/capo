"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgenticPersonaConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_lookup_id_list


class BatchGetAgenticPersonaConfigurationRequest(TypedDict, closed=True):
    agentic_persona_configuration_ids: "capo_workspaces.types.agentic_persona_configuration_lookup_id_list.AgenticPersonaConfigurationLookupIdList"
    """<p>The identifiers of the persona configurations to describe. If you specify an identifier more than once, the response includes it only once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetAgenticPersonaConfigurationRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_persona_configuration_lookup_id_list

    out["AgenticPersonaConfigurationIds"] = (
        capo_workspaces.types.agentic_persona_configuration_lookup_id_list._serialize_aws_json_1_1(
            value["agentic_persona_configuration_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetAgenticPersonaConfigurationRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_persona_configuration_lookup_id_list

    out["AgenticPersonaConfigurationIds"] = (
        capo_workspaces.types.agentic_persona_configuration_lookup_id_list._serialize_cbor(
            value["agentic_persona_configuration_ids"]
        )
    )
    return out
