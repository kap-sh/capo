"""Generated from Smithy shape ``com.amazonaws.appmonetization#AlternativesOutcome``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.comparable_name_list
    import capo_appmonetization.types.dropped_comparable_list


class AlternativesOutcome(TypedDict, closed=True):
    comparables_used: (
        "capo_appmonetization.types.comparable_name_list.ComparableNameList"
    )
    """Names of the comparable apps whose prices were used."""
    comparables_dropped: (
        "capo_appmonetization.types.dropped_comparable_list.DroppedComparableList"
    )
    """Comparable apps that were not used, with the reason."""


# --- restJson1 ser/de ---
def serialize_json(value: AlternativesOutcome) -> dict:
    out: dict = {}
    import capo_appmonetization.types.comparable_name_list

    out["comparablesUsed"] = (
        capo_appmonetization.types.comparable_name_list.serialize_json(
            value["comparables_used"]
        )
    )
    import capo_appmonetization.types.dropped_comparable_list

    out["comparablesDropped"] = (
        capo_appmonetization.types.dropped_comparable_list.serialize_json(
            value["comparables_dropped"]
        )
    )
    return out


def deserialize_json(data: dict) -> AlternativesOutcome:
    out: AlternativesOutcome = {}  # type: ignore[typeddict-item]
    if data.get("comparablesUsed") is not None:
        import capo_appmonetization.types.comparable_name_list

        out["comparables_used"] = (
            capo_appmonetization.types.comparable_name_list.deserialize_json(
                data["comparablesUsed"]
            )
        )
    else:
        out["comparables_used"] = []
    if data.get("comparablesDropped") is not None:
        import capo_appmonetization.types.dropped_comparable_list

        out["comparables_dropped"] = (
            capo_appmonetization.types.dropped_comparable_list.deserialize_json(
                data["comparablesDropped"]
            )
        )
    else:
        out["comparables_dropped"] = []
    return out
