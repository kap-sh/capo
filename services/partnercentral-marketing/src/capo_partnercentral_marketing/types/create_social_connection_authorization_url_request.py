"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#CreateSocialConnectionAuthorizationUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_marketing.types.catalog
    import capo_partnercentral_marketing.types.platform


class CreateSocialConnectionAuthorizationUrlRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_marketing.types.catalog.Catalog"
    """Catalog the connection belongs to."""
    platform: "capo_partnercentral_marketing.types.platform.Platform"
    """Social platform to authorize."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateSocialConnectionAuthorizationUrlRequest) -> dict:
    out: dict = {}
    import capo_partnercentral_marketing.types.catalog

    out["Catalog"] = capo_partnercentral_marketing.types.catalog._serialize_cbor(
        value["catalog"]
    )
    import capo_partnercentral_marketing.types.platform

    out["Platform"] = capo_partnercentral_marketing.types.platform._serialize_cbor(
        value["platform"]
    )
    return out
