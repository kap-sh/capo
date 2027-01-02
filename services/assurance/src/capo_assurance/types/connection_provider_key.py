"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionProviderKey``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import SerializationError
from capo_assurance.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_assurance.types.git_hub_connection_key
    import capo_assurance.types.s3_connection_key
    import capo_assurance.types.share_point_connection_key


class ConnectionProviderKeyS3Member(TypedDict, closed=True):
    s3: "capo_assurance.types.s3_connection_key.S3ConnectionKey"


class ConnectionProviderKeyGithubMember(TypedDict, closed=True):
    github: "capo_assurance.types.git_hub_connection_key.GitHubConnectionKey"


class ConnectionProviderKeySharepointMember(TypedDict, closed=True):
    sharepoint: (
        "capo_assurance.types.share_point_connection_key.SharePointConnectionKey"
    )


ConnectionProviderKey: TypeAlias = (
    ConnectionProviderKeyS3Member
    | ConnectionProviderKeyGithubMember
    | ConnectionProviderKeySharepointMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ConnectionProviderKey) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ConnectionProviderKey: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        import capo_assurance.types.s3_connection_key

        return {
            "s3": capo_assurance.types.s3_connection_key._serialize_cbor(value["s3"])
        }
    elif "github" in value:
        import capo_assurance.types.git_hub_connection_key

        return {
            "github": capo_assurance.types.git_hub_connection_key._serialize_cbor(
                value["github"]
            )
        }
    elif "sharepoint" in value:
        import capo_assurance.types.share_point_connection_key

        return {
            "sharepoint": capo_assurance.types.share_point_connection_key._serialize_cbor(
                value["sharepoint"]
            )
        }
    else:
        raise SerializationError("ConnectionProviderKey: no variant present")
