"""Generated from Smithy shape ``com.amazonaws.assurance#SiteUrlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.site_url

SiteUrlList: TypeAlias = list["capo_assurance.types.site_url.SiteUrl"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SiteUrlList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> SiteUrlList:
    return [item for item in data if item is not None]
