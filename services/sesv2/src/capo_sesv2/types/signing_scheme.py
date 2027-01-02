"""Generated from Smithy shape ``com.amazonaws.sesv2#SigningScheme``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_sesv2.errors import DeserializationError, SerializationError
from capo_sesv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sesv2.types.default_signing_scheme
    import capo_sesv2.types.smime_signing_scheme


class SigningSchemeDefaultSchemeMember(TypedDict, closed=True):
    DefaultScheme: "capo_sesv2.types.default_signing_scheme.DefaultSigningScheme"


class SigningSchemeSmimeSchemeMember(TypedDict, closed=True):
    SmimeScheme: "capo_sesv2.types.smime_signing_scheme.SmimeSigningScheme"


SigningScheme: TypeAlias = (
    SigningSchemeDefaultSchemeMember
    | SigningSchemeSmimeSchemeMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SigningScheme) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SigningScheme: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "DefaultScheme" in value:
        import capo_sesv2.types.default_signing_scheme

        return {
            "DefaultScheme": capo_sesv2.types.default_signing_scheme._serialize_json(
                value["DefaultScheme"]
            )
        }
    elif "SmimeScheme" in value:
        import capo_sesv2.types.smime_signing_scheme

        return {
            "SmimeScheme": capo_sesv2.types.smime_signing_scheme._serialize_json(
                value["SmimeScheme"]
            )
        }
    else:
        raise SerializationError("SigningScheme: no variant present")


def _deserialize_json(data: dict) -> SigningScheme:
    if data.get("DefaultScheme") is not None:
        import capo_sesv2.types.default_signing_scheme

        return {
            "DefaultScheme": capo_sesv2.types.default_signing_scheme._deserialize_json(
                data["DefaultScheme"]
            )
        }
    elif data.get("SmimeScheme") is not None:
        import capo_sesv2.types.smime_signing_scheme

        return {
            "SmimeScheme": capo_sesv2.types.smime_signing_scheme._deserialize_json(
                data["SmimeScheme"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SigningScheme: no recognized variant key")
