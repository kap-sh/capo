"""Generated from Smithy shape ``com.amazonaws.servicecatalog#SourceConnectionDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.last_sync
    import capo_service_catalog.types.source_connection_parameters
    import capo_service_catalog.types.source_type


class SourceConnectionDetail(TypedDict, closed=True):
    type: NotRequired["capo_service_catalog.types.source_type.SourceType"]
    """<p>The only supported <code>SourceConnection</code> type is Codestar.</p>"""
    connection_parameters: NotRequired[
        "capo_service_catalog.types.source_connection_parameters.SourceConnectionParameters"
    ]
    """<p>The connection details based on the connection <code>Type</code>.</p>"""
    last_sync: NotRequired["capo_service_catalog.types.last_sync.LastSync"]
    """<p>Provides details about the product's connection sync and contains the following sub-fields. </p> <ul> <li> <p> <code>LastSyncTime</code> </p> </li> <li> <p> <code>LastSyncStatus</code> </p> </li> <li> <p> <code>LastSyncStatusMessage</code> </p> </li> <li> <p> <code>LastSuccessfulSyncTime</code> </p> </li> <li> <p> <code>LastSuccessfulSyncProvisioningArtifactID</code> </p> </li> </ul>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SourceConnectionDetail:
    out: SourceConnectionDetail = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_service_catalog.types.source_type

        out["type"] = capo_service_catalog.types.source_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("ConnectionParameters") is not None:
        import capo_service_catalog.types.source_connection_parameters

        out["connection_parameters"] = (
            capo_service_catalog.types.source_connection_parameters._deserialize_aws_json_1_1(
                data["ConnectionParameters"]
            )
        )
    if data.get("LastSync") is not None:
        import capo_service_catalog.types.last_sync

        out["last_sync"] = (
            capo_service_catalog.types.last_sync._deserialize_aws_json_1_1(
                data["LastSync"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> SourceConnectionDetail:
    out: SourceConnectionDetail = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_service_catalog.types.source_type

        out["type"] = capo_service_catalog.types.source_type._deserialize_cbor(
            data["Type"]
        )
    if data.get("ConnectionParameters") is not None:
        import capo_service_catalog.types.source_connection_parameters

        out["connection_parameters"] = (
            capo_service_catalog.types.source_connection_parameters._deserialize_cbor(
                data["ConnectionParameters"]
            )
        )
    if data.get("LastSync") is not None:
        import capo_service_catalog.types.last_sync

        out["last_sync"] = capo_service_catalog.types.last_sync._deserialize_cbor(
            data["LastSync"]
        )
    return out
