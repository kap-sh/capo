"""Generated from Smithy shape ``com.amazonaws.securityagent#PrivateConnectionMode``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_securityagent.errors import SerializationError
from capo_securityagent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securityagent.types.self_managed_input
    import capo_securityagent.types.service_managed_input


class PrivateConnectionModeServiceManagedMember(TypedDict, closed=True):
    serviceManaged: "capo_securityagent.types.service_managed_input.ServiceManagedInput"


class PrivateConnectionModeSelfManagedMember(TypedDict, closed=True):
    selfManaged: "capo_securityagent.types.self_managed_input.SelfManagedInput"


PrivateConnectionMode: TypeAlias = (
    PrivateConnectionModeServiceManagedMember
    | PrivateConnectionModeSelfManagedMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: PrivateConnectionMode) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PrivateConnectionMode: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "serviceManaged" in value:
        import capo_securityagent.types.service_managed_input

        return {
            "serviceManaged": capo_securityagent.types.service_managed_input._serialize_json(
                value["serviceManaged"]
            )
        }
    elif "selfManaged" in value:
        import capo_securityagent.types.self_managed_input

        return {
            "selfManaged": capo_securityagent.types.self_managed_input._serialize_json(
                value["selfManaged"]
            )
        }
    else:
        raise SerializationError("PrivateConnectionMode: no variant present")


def _redact_sensitive(value: PrivateConnectionMode) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "serviceManaged" in value:
        import capo_securityagent.types.service_managed_input

        out["serviceManaged"] = (
            capo_securityagent.types.service_managed_input._redact_sensitive(
                value["serviceManaged"]
            )
        )
    if "selfManaged" in value:
        import capo_securityagent.types.self_managed_input

        out["selfManaged"] = (
            capo_securityagent.types.self_managed_input._redact_sensitive(
                value["selfManaged"]
            )
        )
    return out
