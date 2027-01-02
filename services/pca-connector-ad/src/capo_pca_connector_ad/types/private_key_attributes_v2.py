"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#PrivateKeyAttributesV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.crypto_providers_list
    import capo_pca_connector_ad.types.key_spec


class PrivateKeyAttributesV2(TypedDict, closed=True):
    minimal_key_length: "int"
    """<p>Set the minimum key length of the private key.</p>"""
    key_spec: "capo_pca_connector_ad.types.key_spec.KeySpec"
    """<p>Defines the purpose of the private key. Set it to "KEY_EXCHANGE" or "SIGNATURE" value.</p>"""
    crypto_providers: NotRequired[
        "capo_pca_connector_ad.types.crypto_providers_list.CryptoProvidersList"
    ]
    """<p>Defines the cryptographic providers used to generate the private key.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PrivateKeyAttributesV2) -> dict:
    out: dict = {}
    out["MinimalKeyLength"] = value["minimal_key_length"]
    import capo_pca_connector_ad.types.key_spec

    out["KeySpec"] = capo_pca_connector_ad.types.key_spec._serialize_json(
        value["key_spec"]
    )
    if "crypto_providers" in value:
        import capo_pca_connector_ad.types.crypto_providers_list

        out["CryptoProviders"] = (
            capo_pca_connector_ad.types.crypto_providers_list._serialize_json(
                value["crypto_providers"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PrivateKeyAttributesV2:
    out: PrivateKeyAttributesV2 = {}  # type: ignore[typeddict-item]
    if data.get("MinimalKeyLength") is not None:
        out["minimal_key_length"] = data["MinimalKeyLength"]
    else:
        out["minimal_key_length"] = 0
    if data.get("KeySpec") is not None:
        import capo_pca_connector_ad.types.key_spec

        out["key_spec"] = capo_pca_connector_ad.types.key_spec._deserialize_json(
            data["KeySpec"]
        )
    else:
        import typing

        out["key_spec"] = typing.cast(
            "capo_pca_connector_ad.types.key_spec.KeySpec", ""
        )
    if data.get("CryptoProviders") is not None:
        import capo_pca_connector_ad.types.crypto_providers_list

        out["crypto_providers"] = (
            capo_pca_connector_ad.types.crypto_providers_list._deserialize_json(
                data["CryptoProviders"]
            )
        )
    return out
