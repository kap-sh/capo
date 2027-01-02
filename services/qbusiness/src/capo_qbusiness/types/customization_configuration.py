"""Generated from Smithy shape ``com.amazonaws.qbusiness#CustomizationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.custom_css_url
    import capo_qbusiness.types.favicon_url
    import capo_qbusiness.types.font_url
    import capo_qbusiness.types.logo_url


class CustomizationConfiguration(TypedDict, closed=True):
    custom_css_url: NotRequired["capo_qbusiness.types.custom_css_url.CustomCSSUrl"]
    """<p>Provides the URL where the custom CSS file is hosted for an Amazon Q web experience.</p>"""
    logo_url: NotRequired["capo_qbusiness.types.logo_url.LogoUrl"]
    """<p>Provides the URL where the custom logo file is hosted for an Amazon Q web experience.</p>"""
    font_url: NotRequired["capo_qbusiness.types.font_url.FontUrl"]
    """<p>Provides the URL where the custom font file is hosted for an Amazon Q web experience.</p>"""
    favicon_url: NotRequired["capo_qbusiness.types.favicon_url.FaviconUrl"]
    """<p>Provides the URL where the custom favicon file is hosted for an Amazon Q web experience.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomizationConfiguration) -> dict:
    out: dict = {}
    if "custom_css_url" in value:
        out["customCSSUrl"] = value["custom_css_url"]
    if "logo_url" in value:
        out["logoUrl"] = value["logo_url"]
    if "font_url" in value:
        out["fontUrl"] = value["font_url"]
    if "favicon_url" in value:
        out["faviconUrl"] = value["favicon_url"]
    return out


def _deserialize_json(data: dict) -> CustomizationConfiguration:
    out: CustomizationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("customCSSUrl") is not None:
        out["custom_css_url"] = data["customCSSUrl"]
    if data.get("logoUrl") is not None:
        out["logo_url"] = data["logoUrl"]
    if data.get("fontUrl") is not None:
        out["font_url"] = data["fontUrl"]
    if data.get("faviconUrl") is not None:
        out["favicon_url"] = data["faviconUrl"]
    return out
