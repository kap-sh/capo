"""Generated from Smithy shape ``com.amazonaws.amplifygen3#SkewProtectionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.cookie_max_age_seconds
    import capo_amplifygen3.types.skew_protection_status


class SkewProtectionConfig(TypedDict, closed=True):
    status: NotRequired[
        "capo_amplifygen3.types.skew_protection_status.SkewProtectionStatus"
    ]
    """<p>The status of the resource.</p>"""
    cookie_max_age_seconds: NotRequired[
        "capo_amplifygen3.types.cookie_max_age_seconds.CookieMaxAgeSeconds"
    ]
    """<p>The maximum age, in seconds, of the version skew protection cookie.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SkewProtectionConfig) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_amplifygen3.types.skew_protection_status

        out["Status"] = capo_amplifygen3.types.skew_protection_status._serialize_json(
            value["status"]
        )
    if "cookie_max_age_seconds" in value:
        out["CookieMaxAgeSeconds"] = value["cookie_max_age_seconds"]
    return out


def _deserialize_json(data: dict) -> SkewProtectionConfig:
    out: SkewProtectionConfig = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.skew_protection_status

        out["status"] = capo_amplifygen3.types.skew_protection_status._deserialize_json(
            data["Status"]
        )
    if data.get("CookieMaxAgeSeconds") is not None:
        out["cookie_max_age_seconds"] = data["CookieMaxAgeSeconds"]
    return out
