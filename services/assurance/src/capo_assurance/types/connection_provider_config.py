"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionProviderConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import SerializationError
from capo_assurance.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_assurance.types.git_hub_connection_config
    import capo_assurance.types.s3_connection_config
    import capo_assurance.types.share_point_connection_config


class ConnectionProviderConfigS3Member(TypedDict, closed=True):
    s3: "capo_assurance.types.s3_connection_config.S3ConnectionConfig"


class ConnectionProviderConfigGithubMember(TypedDict, closed=True):
    github: "capo_assurance.types.git_hub_connection_config.GitHubConnectionConfig"


class ConnectionProviderConfigSharepointMember(TypedDict, closed=True):
    sharepoint: (
        "capo_assurance.types.share_point_connection_config.SharePointConnectionConfig"
    )


ConnectionProviderConfig: TypeAlias = (
    ConnectionProviderConfigS3Member
    | ConnectionProviderConfigGithubMember
    | ConnectionProviderConfigSharepointMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionProviderConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConnectionProviderConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        import capo_assurance.types.s3_connection_config

        return {
            "s3": capo_assurance.types.s3_connection_config._serialize_cbor(value["s3"])
        }
    elif "github" in value:
        import capo_assurance.types.git_hub_connection_config

        return {
            "github": capo_assurance.types.git_hub_connection_config._serialize_cbor(
                value["github"]
            )
        }
    elif "sharepoint" in value:
        import capo_assurance.types.share_point_connection_config

        return {
            "sharepoint": capo_assurance.types.share_point_connection_config._serialize_cbor(
                value["sharepoint"]
            )
        }
    else:
        raise SerializationError("ConnectionProviderConfig: no variant present")
