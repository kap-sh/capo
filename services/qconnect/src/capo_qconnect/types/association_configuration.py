"""Generated from Smithy shape ``com.amazonaws.qconnect#AssociationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.ai_agent_association_configuration_type
    import capo_qconnect.types.association_configuration_data
    import capo_qconnect.types.uuid


class AssociationConfiguration(TypedDict, closed=True):
    association_id: NotRequired["capo_qconnect.types.uuid.Uuid"]
    """<p>The identifier of the association for this Association Configuration.</p>"""
    association_type: NotRequired[
        "capo_qconnect.types.ai_agent_association_configuration_type.AIAgentAssociationConfigurationType"
    ]
    """<p>The type of the association for this Association Configuration.</p>"""
    association_configuration_data: NotRequired[
        "capo_qconnect.types.association_configuration_data.AssociationConfigurationData"
    ]
    """<p>The data of the configuration for an Amazon Q in Connect Assistant Association.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociationConfiguration) -> dict:
    out: dict = {}
    if "association_id" in value:
        out["associationId"] = value["association_id"]
    if "association_type" in value:
        out["associationType"] = value["association_type"]
    if "association_configuration_data" in value:
        import capo_qconnect.types.association_configuration_data

        out["associationConfigurationData"] = (
            capo_qconnect.types.association_configuration_data._serialize_json(
                value["association_configuration_data"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AssociationConfiguration:
    out: AssociationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("associationId") is not None:
        out["association_id"] = data["associationId"]
    if data.get("associationType") is not None:
        out["association_type"] = data["associationType"]
    if data.get("associationConfigurationData") is not None:
        import capo_qconnect.types.association_configuration_data

        out["association_configuration_data"] = (
            capo_qconnect.types.association_configuration_data._deserialize_json(
                data["associationConfigurationData"]
            )
        )
    return out
