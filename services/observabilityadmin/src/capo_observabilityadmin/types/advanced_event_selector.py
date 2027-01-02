"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#AdvancedEventSelector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.field_selectors


class AdvancedEventSelector(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>An optional, descriptive name for an advanced event selector, such as "Log data events for only two S3 buckets".</p>"""
    field_selectors: "capo_observabilityadmin.types.field_selectors.FieldSelectors"
    """<p>Contains all selector statements in an advanced event selector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AdvancedEventSelector) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    import capo_observabilityadmin.types.field_selectors

    out["FieldSelectors"] = (
        capo_observabilityadmin.types.field_selectors._serialize_json(
            value["field_selectors"]
        )
    )
    return out


def _deserialize_json(data: dict) -> AdvancedEventSelector:
    out: AdvancedEventSelector = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("FieldSelectors") is not None:
        import capo_observabilityadmin.types.field_selectors

        out["field_selectors"] = (
            capo_observabilityadmin.types.field_selectors._deserialize_json(
                data["FieldSelectors"]
            )
        )
    else:
        out["field_selectors"] = []
    return out
