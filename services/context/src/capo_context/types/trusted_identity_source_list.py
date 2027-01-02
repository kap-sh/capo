"""Generated from Smithy shape ``com.amazonaws.context#TrustedIdentitySourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.trusted_identity_source

TrustedIdentitySourceList: TypeAlias = list[
    "capo_context.types.trusted_identity_source.TrustedIdentitySource"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TrustedIdentitySourceList) -> list:
    import capo_context.types.trusted_identity_source

    out: list = []
    for item in value:
        out.append(capo_context.types.trusted_identity_source._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> TrustedIdentitySourceList:
    import capo_context.types.trusted_identity_source

    out: TrustedIdentitySourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.trusted_identity_source._deserialize_cbor(item))
    return out
