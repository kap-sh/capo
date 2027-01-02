"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiSelectionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_selection_mode
    import capo_apiportal.types.rule_filter_list


class ApiSelectionConfiguration(TypedDict, closed=True):
    api_selection_mode: "capo_apiportal.types.api_selection_mode.ApiSelectionMode"
    rule_filters: NotRequired["capo_apiportal.types.rule_filter_list.RuleFilterList"]
    """Required for RULE_BASED, rejected for CUSTOM. Filters are combined with AND, the values within one filter with OR, and evaluated only over the account's Managed APIs. Replaced as a whole on update, not merged."""


# --- restJson1 ser/de ---
def _serialize_json(value: ApiSelectionConfiguration) -> dict:
    out: dict = {}
    import capo_apiportal.types.api_selection_mode

    out["apiSelectionMode"] = capo_apiportal.types.api_selection_mode._serialize_json(
        value["api_selection_mode"]
    )
    if "rule_filters" in value:
        import capo_apiportal.types.rule_filter_list

        out["ruleFilters"] = capo_apiportal.types.rule_filter_list._serialize_json(
            value["rule_filters"]
        )
    return out


def _deserialize_json(data: dict) -> ApiSelectionConfiguration:
    out: ApiSelectionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("apiSelectionMode") is not None:
        import capo_apiportal.types.api_selection_mode

        out["api_selection_mode"] = (
            capo_apiportal.types.api_selection_mode._deserialize_json(
                data["apiSelectionMode"]
            )
        )
    else:
        import typing

        out["api_selection_mode"] = typing.cast(
            "capo_apiportal.types.api_selection_mode.ApiSelectionMode", ""
        )
    if data.get("ruleFilters") is not None:
        import capo_apiportal.types.rule_filter_list

        out["rule_filters"] = capo_apiportal.types.rule_filter_list._deserialize_json(
            data["ruleFilters"]
        )
    return out
