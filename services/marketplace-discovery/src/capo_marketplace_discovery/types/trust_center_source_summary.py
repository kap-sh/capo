"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterSourceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.resource_content_type
    import capo_marketplace_discovery.types.trust_center_provider


class TrustCenterSourceSummary(TypedDict, closed=True):
    content_type: (
        "capo_marketplace_discovery.types.resource_content_type.ResourceContentType"
    )
    """<p>The format of the trust center source value.</p>"""
    value: "str"
    """<p>The URL of the trust center.</p>"""
    display_name: NotRequired["str"]
    """<p>The trust center provider name displayed to you.</p>"""
    provider: (
        "capo_marketplace_discovery.types.trust_center_provider.TrustCenterProvider"
    )
    """<p>The provider hosting the trust center.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TrustCenterSourceSummary:
    out: TrustCenterSourceSummary = {}  # type: ignore[typeddict-item]
    if data.get("contentType") is not None:
        import capo_marketplace_discovery.types.resource_content_type

        out["content_type"] = (
            capo_marketplace_discovery.types.resource_content_type._deserialize_json(
                data["contentType"]
            )
        )
    else:
        import typing

        out["content_type"] = typing.cast(
            "capo_marketplace_discovery.types.resource_content_type.ResourceContentType",
            "",
        )
    if data.get("value") is not None:
        out["value"] = data["value"]
    else:
        out["value"] = ""
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("provider") is not None:
        import capo_marketplace_discovery.types.trust_center_provider

        out["provider"] = (
            capo_marketplace_discovery.types.trust_center_provider._deserialize_json(
                data["provider"]
            )
        )
    else:
        import typing

        out["provider"] = typing.cast(
            "capo_marketplace_discovery.types.trust_center_provider.TrustCenterProvider",
            "",
        )
    return out
