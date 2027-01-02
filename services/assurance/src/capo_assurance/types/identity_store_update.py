"""Generated from Smithy shape ``com.amazonaws.assurance#IdentityStoreUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import SerializationError
from capo_assurance.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_assurance.types.identity_store_config


class IdentityStoreUpdateConfigMember(TypedDict, closed=True):
    config: "capo_assurance.types.identity_store_config.IdentityStoreConfig"


class IdentityStoreUpdateDisabledMember(TypedDict, closed=True):
    disabled: "bool"


IdentityStoreUpdate: TypeAlias = (
    IdentityStoreUpdateConfigMember
    | IdentityStoreUpdateDisabledMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IdentityStoreUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"IdentityStoreUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "config" in value:
        import capo_assurance.types.identity_store_config

        return {
            "config": capo_assurance.types.identity_store_config._serialize_cbor(
                value["config"]
            )
        }
    elif "disabled" in value:
        return {"disabled": value["disabled"]}
    else:
        raise SerializationError("IdentityStoreUpdate: no variant present")
