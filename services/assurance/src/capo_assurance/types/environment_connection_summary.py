"""Generated from Smithy shape ``com.amazonaws.assurance#EnvironmentConnectionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.connection_id
    import capo_assurance.types.connection_status
    import capo_assurance.types.connection_type
    import capo_assurance.types.git_hub_connection_details
    import capo_assurance.types.s3_connection_details
    import capo_assurance.types.share_point_connection_details


class EnvironmentConnectionSummary(TypedDict, closed=True):
    connection_type: "capo_assurance.types.connection_type.ConnectionType"
    """<p>The type of provider for the connection.</p>"""
    status: "capo_assurance.types.connection_status.ConnectionStatus"
    """<p>The current lifecycle state of the environment connection.</p>"""
    connection_id: NotRequired["capo_assurance.types.connection_id.ConnectionId"]
    """<p>The ID of the connection. Pass it as <code>connectionId</code> to <code>ListConnectionItems</code>, <code>PutEvidence</code>, and <code>DeleteEnvironmentConnection</code>. An environment can have more than one connection to the same provider, and this ID identifies one of them.</p> <p>An Amazon S3 connection doesn't have this value. To identify an Amazon S3 connection, use <code>s3.sourceUri</code>.</p>"""
    s3: NotRequired["capo_assurance.types.s3_connection_details.S3ConnectionDetails"]
    """<p>The configuration of an Amazon S3 connection. Present when <code>connectionType</code> is <code>s3</code>.</p>"""
    github: NotRequired[
        "capo_assurance.types.git_hub_connection_details.GitHubConnectionDetails"
    ]
    """<p>The configuration of a GitHub connection. The summary includes this field when <code>connectionType</code> is <code>github</code>.</p>"""
    sharepoint: NotRequired[
        "capo_assurance.types.share_point_connection_details.SharePointConnectionDetails"
    ]
    """<p>The configuration of a SharePoint connection. The summary includes this field when <code>connectionType</code> is <code>sharepoint</code>.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the connection was created.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnvironmentConnectionSummary) -> dict:
    out: dict = {}
    import capo_assurance.types.connection_type

    out["connectionType"] = capo_assurance.types.connection_type.serialize_cbor(
        value["connection_type"]
    )
    import capo_assurance.types.connection_status

    out["status"] = capo_assurance.types.connection_status.serialize_cbor(
        value["status"]
    )
    if "connection_id" in value:
        out["connectionId"] = value["connection_id"]
    if "s3" in value:
        import capo_assurance.types.s3_connection_details

        out["s3"] = capo_assurance.types.s3_connection_details.serialize_cbor(
            value["s3"]
        )
    if "github" in value:
        import capo_assurance.types.git_hub_connection_details

        out["github"] = capo_assurance.types.git_hub_connection_details.serialize_cbor(
            value["github"]
        )
    if "sharepoint" in value:
        import capo_assurance.types.share_point_connection_details

        out["sharepoint"] = (
            capo_assurance.types.share_point_connection_details.serialize_cbor(
                value["sharepoint"]
            )
        )
    if "created_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    return out


def deserialize_cbor(data: dict) -> EnvironmentConnectionSummary:
    out: EnvironmentConnectionSummary = {}  # type: ignore[typeddict-item]
    if data.get("connectionType") is not None:
        import capo_assurance.types.connection_type

        out["connection_type"] = capo_assurance.types.connection_type.deserialize_cbor(
            data["connectionType"]
        )
    else:
        import typing

        out["connection_type"] = typing.cast(
            "capo_assurance.types.connection_type.ConnectionType", ""
        )
    if data.get("status") is not None:
        import capo_assurance.types.connection_status

        out["status"] = capo_assurance.types.connection_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.connection_status.ConnectionStatus", ""
        )
    if data.get("connectionId") is not None:
        out["connection_id"] = data["connectionId"]
    if data.get("s3") is not None:
        import capo_assurance.types.s3_connection_details

        out["s3"] = capo_assurance.types.s3_connection_details.deserialize_cbor(
            data["s3"]
        )
    if data.get("github") is not None:
        import capo_assurance.types.git_hub_connection_details

        out["github"] = (
            capo_assurance.types.git_hub_connection_details.deserialize_cbor(
                data["github"]
            )
        )
    if data.get("sharepoint") is not None:
        import capo_assurance.types.share_point_connection_details

        out["sharepoint"] = (
            capo_assurance.types.share_point_connection_details.deserialize_cbor(
                data["sharepoint"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    return out
