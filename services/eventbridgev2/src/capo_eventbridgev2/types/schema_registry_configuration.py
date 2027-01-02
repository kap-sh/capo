"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#SchemaRegistryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eventbridgev2.types.confluent_public_registry_configuration
    import capo_eventbridgev2.types.schema_registry_uri


class SchemaRegistryConfiguration(TypedDict, closed=True):
    registry_uri: "capo_eventbridgev2.types.schema_registry_uri.SchemaRegistryUri"
    """<p>Glue Schema Registry ARN, or Confluent Cloud HTTPS URL.</p>"""
    confluent_public_registry_configuration: NotRequired[
        "capo_eventbridgev2.types.confluent_public_registry_configuration.ConfluentPublicRegistryConfiguration"
    ]
    """<p>Required when RegistryUri is an HTTPS URL. Provides Connection-based auth for Confluent Cloud.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SchemaRegistryConfiguration) -> dict:
    out: dict = {}
    out["RegistryUri"] = value["registry_uri"]
    if "confluent_public_registry_configuration" in value:
        import capo_eventbridgev2.types.confluent_public_registry_configuration

        out["ConfluentPublicRegistryConfiguration"] = (
            capo_eventbridgev2.types.confluent_public_registry_configuration._serialize_cbor(
                value["confluent_public_registry_configuration"]
            )
        )
    return out
