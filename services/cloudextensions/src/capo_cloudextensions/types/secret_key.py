"""Generated from Smithy shape ``com.amazonaws.cloudextensions#SecretKey``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError, SerializationError
from capo_cloudextensions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudextensions.types.secret_literal
    import capo_cloudextensions.types.secret_reference


class SecretKeyLiteralMember(TypedDict, closed=True):
    literal: "capo_cloudextensions.types.secret_literal.SecretLiteral"


class SecretKeyReferenceMember(TypedDict, closed=True):
    reference: "capo_cloudextensions.types.secret_reference.SecretReference"


SecretKey: TypeAlias = (
    SecretKeyLiteralMember | SecretKeyReferenceMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SecretKey) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SecretKey: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "literal" in value:
        return {"literal": value["literal"]}
    elif "reference" in value:
        return {"reference": value["reference"]}
    else:
        raise SerializationError("SecretKey: no variant present")


def _deserialize_json(data: dict) -> SecretKey:
    if data.get("literal") is not None:
        return {"literal": data["literal"]}
    elif data.get("reference") is not None:
        return {"reference": data["reference"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SecretKey: no recognized variant key")


def _redact_sensitive(value: SecretKey) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "literal" in value:
        out["literal"] = "*** Sensitive Data Redacted ***"
    return out
