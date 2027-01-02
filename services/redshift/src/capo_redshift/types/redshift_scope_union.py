"""Generated from Smithy shape ``com.amazonaws.redshift#RedshiftScopeUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_redshift._protocol.xml import Element
from capo_redshift.errors import DeserializationError, SerializationError
from capo_redshift.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_redshift.types.connect


class RedshiftScopeUnionConnectMember(TypedDict, closed=True):
    Connect: "capo_redshift.types.connect.Connect"


RedshiftScopeUnion: TypeAlias = RedshiftScopeUnionConnectMember | UnknownUnionMember


# --- awsQuery ser/de ---
def _serialize_query(
    value: RedshiftScopeUnion, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if "$unknown" in value:
        raise SerializationError(
            f"RedshiftScopeUnion: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Connect" in value:
        import capo_redshift.types.connect

        capo_redshift.types.connect._serialize_query(
            value["Connect"], pairs, f"{prefix}.Connect"
        )
    else:
        raise SerializationError("RedshiftScopeUnion: no variant present")


def _deserialize_query(el: Element) -> RedshiftScopeUnion:
    for child in el:
        if child.tag == "Connect":
            import capo_redshift.types.connect

            return {"Connect": capo_redshift.types.connect._deserialize_query(child)}
        else:
            return {"$unknown": {"name": child.tag}}
    raise DeserializationError("RedshiftScopeUnion: no recognized variant element")
