"""Generated from Smithy shape ``com.amazonaws.cloudextensions#InterfaceOptions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError, SerializationError
from capo_cloudextensions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudextensions.types.http_interface_options


class InterfaceOptionsHttpMember(TypedDict, closed=True):
    http: "capo_cloudextensions.types.http_interface_options.HttpInterfaceOptions"


InterfaceOptions: TypeAlias = InterfaceOptionsHttpMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: InterfaceOptions) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InterfaceOptions: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "http" in value:
        import capo_cloudextensions.types.http_interface_options

        return {
            "http": capo_cloudextensions.types.http_interface_options._serialize_json(
                value["http"]
            )
        }
    else:
        raise SerializationError("InterfaceOptions: no variant present")


def _deserialize_json(data: dict) -> InterfaceOptions:
    if data.get("http") is not None:
        import capo_cloudextensions.types.http_interface_options

        return {
            "http": capo_cloudextensions.types.http_interface_options._deserialize_json(
                data["http"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("InterfaceOptions: no recognized variant key")


def _redact_sensitive(value: InterfaceOptions) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "http" in value:
        import capo_cloudextensions.types.http_interface_options

        out["http"] = (
            capo_cloudextensions.types.http_interface_options._redact_sensitive(
                value["http"]
            )
        )
    return out
