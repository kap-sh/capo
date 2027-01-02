"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DataStoreResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.optional_boolean
    import capo_customer_profiles.types.readiness


class DataStoreResponse(TypedDict, closed=True):
    enabled: NotRequired[
        "capo_customer_profiles.types.optional_boolean.optionalBoolean"
    ]
    """<p>True if data store is enabled for this domain</p>"""
    readiness: NotRequired["capo_customer_profiles.types.readiness.Readiness"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataStoreResponse:
    out: DataStoreResponse = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    if data.get("Readiness") is not None:
        import capo_customer_profiles.types.readiness

        out["readiness"] = capo_customer_profiles.types.readiness._deserialize_json(
            data["Readiness"]
        )
    return out
