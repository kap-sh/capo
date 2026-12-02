"""Generated from Smithy shape ``com.amazonaws.appmonetization#AlternativeInputs``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.comparable_list
    import capo_appmonetization.types.comparables_opt_in
    import capo_appmonetization.types.outside_option_list


class AlternativeInputs(TypedDict, closed=True):
    comparables_opt_in: NotRequired[
        "capo_appmonetization.types.comparables_opt_in.ComparablesOptIn"
    ]
    """The developer's explicit answer to whether comparable apps' public prices may be used. Required when `comparables` is sent. Absent otherwise: OPTED_OUT. Never inferred as OPTED_IN."""
    comparables: NotRequired[
        "capo_appmonetization.types.comparable_list.ComparableList"
    ]
    """Comparable apps, each read from its public pricing page, used only when `comparablesOptIn` is OPTED_IN. Each usable one becomes an alternative customers weigh against the app. At most 5 are used, best quality first; the rest, and any that cannot be used, are returned in `alternatives.comparablesDropped` with the reason. With OPTED_OUT they are still validated, but not used and not listed there. Absent: no comparables."""
    outside_options: NotRequired[
        "capo_appmonetization.types.outside_option_list.OutsideOptionList"
    ]
    """What customers do today without any product, such as doing the task by hand. Each one is an alternative customers weigh against the app, at its `monthlyCost`. These are not products, so they need no `comparablesOptIn`. Absent: none."""


# --- restJson1 ser/de ---
def serialize_json(value: AlternativeInputs) -> dict:
    out: dict = {}
    if "comparables_opt_in" in value:
        import capo_appmonetization.types.comparables_opt_in

        out["comparablesOptIn"] = (
            capo_appmonetization.types.comparables_opt_in.serialize_json(
                value["comparables_opt_in"]
            )
        )
    if "comparables" in value:
        import capo_appmonetization.types.comparable_list

        out["comparables"] = capo_appmonetization.types.comparable_list.serialize_json(
            value["comparables"]
        )
    if "outside_options" in value:
        import capo_appmonetization.types.outside_option_list

        out["outsideOptions"] = (
            capo_appmonetization.types.outside_option_list.serialize_json(
                value["outside_options"]
            )
        )
    return out


def deserialize_json(data: dict) -> AlternativeInputs:
    out: AlternativeInputs = {}  # type: ignore[typeddict-item]
    if data.get("comparablesOptIn") is not None:
        import capo_appmonetization.types.comparables_opt_in

        out["comparables_opt_in"] = (
            capo_appmonetization.types.comparables_opt_in.deserialize_json(
                data["comparablesOptIn"]
            )
        )
    if data.get("comparables") is not None:
        import capo_appmonetization.types.comparable_list

        out["comparables"] = (
            capo_appmonetization.types.comparable_list.deserialize_json(
                data["comparables"]
            )
        )
    if data.get("outsideOptions") is not None:
        import capo_appmonetization.types.outside_option_list

        out["outside_options"] = (
            capo_appmonetization.types.outside_option_list.deserialize_json(
                data["outsideOptions"]
            )
        )
    return out


def redact_sensitive(value: AlternativeInputs) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "comparables" in value:
        import capo_appmonetization.types.comparable_list

        out["comparables"] = (
            capo_appmonetization.types.comparable_list.redact_sensitive(
                value["comparables"]
            )
        )
    if "outside_options" in value:
        import capo_appmonetization.types.outside_option_list

        out["outside_options"] = (
            capo_appmonetization.types.outside_option_list.redact_sensitive(
                value["outside_options"]
            )
        )
    return out
