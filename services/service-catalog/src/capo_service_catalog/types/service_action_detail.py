"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ServiceActionDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.service_action_definition_map
    import capo_service_catalog.types.service_action_summary


class ServiceActionDetail(TypedDict, closed=True):
    service_action_summary: NotRequired[
        "capo_service_catalog.types.service_action_summary.ServiceActionSummary"
    ]
    """<p>Summary information about the self-service action.</p>"""
    definition: NotRequired[
        "capo_service_catalog.types.service_action_definition_map.ServiceActionDefinitionMap"
    ]
    """<p>A map that defines the self-service action.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceActionDetail:
    out: ServiceActionDetail = {}  # type: ignore[typeddict-item]
    if data.get("ServiceActionSummary") is not None:
        import capo_service_catalog.types.service_action_summary

        out["service_action_summary"] = (
            capo_service_catalog.types.service_action_summary._deserialize_aws_json_1_1(
                data["ServiceActionSummary"]
            )
        )
    if data.get("Definition") is not None:
        import capo_service_catalog.types.service_action_definition_map

        out["definition"] = (
            capo_service_catalog.types.service_action_definition_map._deserialize_aws_json_1_1(
                data["Definition"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ServiceActionDetail:
    out: ServiceActionDetail = {}  # type: ignore[typeddict-item]
    if data.get("ServiceActionSummary") is not None:
        import capo_service_catalog.types.service_action_summary

        out["service_action_summary"] = (
            capo_service_catalog.types.service_action_summary._deserialize_cbor(
                data["ServiceActionSummary"]
            )
        )
    if data.get("Definition") is not None:
        import capo_service_catalog.types.service_action_definition_map

        out["definition"] = (
            capo_service_catalog.types.service_action_definition_map._deserialize_cbor(
                data["Definition"]
            )
        )
    return out
