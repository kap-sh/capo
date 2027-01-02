"""Generated from Smithy shape ``com.amazonaws.redshift#NamespaceIdentifierUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_redshift.errors import SerializationError
from capo_redshift.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_redshift.types.provisioned_identifier
    import capo_redshift.types.serverless_identifier


class NamespaceIdentifierUnionServerlessIdentifierMember(TypedDict, closed=True):
    ServerlessIdentifier: (
        "capo_redshift.types.serverless_identifier.ServerlessIdentifier"
    )


class NamespaceIdentifierUnionProvisionedIdentifierMember(TypedDict, closed=True):
    ProvisionedIdentifier: (
        "capo_redshift.types.provisioned_identifier.ProvisionedIdentifier"
    )


NamespaceIdentifierUnion: TypeAlias = (
    NamespaceIdentifierUnionServerlessIdentifierMember
    | NamespaceIdentifierUnionProvisionedIdentifierMember
    | UnknownUnionMember
)


# --- awsQuery ser/de ---
def _serialize_query(
    value: NamespaceIdentifierUnion, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if "$unknown" in value:
        raise SerializationError(
            f"NamespaceIdentifierUnion: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ServerlessIdentifier" in value:
        import capo_redshift.types.serverless_identifier

        capo_redshift.types.serverless_identifier._serialize_query(
            value["ServerlessIdentifier"], pairs, f"{prefix}.ServerlessIdentifier"
        )
    elif "ProvisionedIdentifier" in value:
        import capo_redshift.types.provisioned_identifier

        capo_redshift.types.provisioned_identifier._serialize_query(
            value["ProvisionedIdentifier"], pairs, f"{prefix}.ProvisionedIdentifier"
        )
    else:
        raise SerializationError("NamespaceIdentifierUnion: no variant present")
