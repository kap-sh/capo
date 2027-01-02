"""Generated from Smithy shape ``com.amazonaws.glue#FederatedCatalog``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.federation_identifier
    import capo_glue.types.name_string
    import capo_glue.types.sync_configuration


class FederatedCatalog(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_glue.types.federation_identifier.FederationIdentifier"
    ]
    """<p>A unique identifier for the federated catalog.</p>"""
    connection_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the connection to an external data source, for example a Redshift-federated catalog.</p>"""
    connection_type: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The type of connection used to access the federated catalog, specifying the protocol or method for connection to the external data source.</p>"""
    sync_configuration: NotRequired[
        "capo_glue.types.sync_configuration.SyncConfiguration"
    ]
    """<p>Configuration for synchronizing assets and lineage from the external data source into the federated catalog.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FederatedCatalog) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["Identifier"] = value["identifier"]
    if "connection_name" in value:
        out["ConnectionName"] = value["connection_name"]
    if "connection_type" in value:
        out["ConnectionType"] = value["connection_type"]
    if "sync_configuration" in value:
        import capo_glue.types.sync_configuration

        out["SyncConfiguration"] = (
            capo_glue.types.sync_configuration._serialize_aws_json_1_1(
                value["sync_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> FederatedCatalog:
    out: FederatedCatalog = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    if data.get("ConnectionName") is not None:
        out["connection_name"] = data["ConnectionName"]
    if data.get("ConnectionType") is not None:
        out["connection_type"] = data["ConnectionType"]
    if data.get("SyncConfiguration") is not None:
        import capo_glue.types.sync_configuration

        out["sync_configuration"] = (
            capo_glue.types.sync_configuration._deserialize_aws_json_1_1(
                data["SyncConfiguration"]
            )
        )
    return out
