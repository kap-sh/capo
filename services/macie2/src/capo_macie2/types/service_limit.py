"""Generated from Smithy shape ``com.amazonaws.macie2#ServiceLimit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__long
    import capo_macie2.types.unit


class ServiceLimit(TypedDict, closed=True):
    is_service_limited: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the account has met the quota that corresponds to the metric specified by the UsageByAccount.type field in the response.</p>"""
    unit: NotRequired["capo_macie2.types.unit.Unit"]
    """<p>The unit of measurement for the value specified by the value field.</p>"""
    value: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The value for the metric specified by the UsageByAccount.type field in the response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceLimit:
    out: ServiceLimit = {}  # type: ignore[typeddict-item]
    if data.get("isServiceLimited") is not None:
        out["is_service_limited"] = data["isServiceLimited"]
    if data.get("unit") is not None:
        import capo_macie2.types.unit

        out["unit"] = capo_macie2.types.unit._deserialize_json(data["unit"])
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
