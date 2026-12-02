"""Generated from Smithy shape ``com.amazonaws.apiportal#RuleFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.rule_filter_key
    import capo_apiportal.types.rule_filter_value_list


class RuleFilter(TypedDict, closed=True):
    key: "capo_apiportal.types.rule_filter_key.RuleFilterKey"
    values: "capo_apiportal.types.rule_filter_value_list.RuleFilterValueList"
    """The values to match. The filter matches when the attribute equals any of them."""


# --- restJson1 ser/de ---
def serialize_json(value: RuleFilter) -> dict:
    out: dict = {}
    import capo_apiportal.types.rule_filter_key

    out["key"] = capo_apiportal.types.rule_filter_key.serialize_json(value["key"])
    import capo_apiportal.types.rule_filter_value_list

    out["values"] = capo_apiportal.types.rule_filter_value_list.serialize_json(
        value["values"]
    )
    return out


def deserialize_json(data: dict) -> RuleFilter:
    out: RuleFilter = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        import capo_apiportal.types.rule_filter_key

        out["key"] = capo_apiportal.types.rule_filter_key.deserialize_json(data["key"])
    else:
        import typing

        out["key"] = typing.cast(
            "capo_apiportal.types.rule_filter_key.RuleFilterKey", ""
        )
    if data.get("values") is not None:
        import capo_apiportal.types.rule_filter_value_list

        out["values"] = capo_apiportal.types.rule_filter_value_list.deserialize_json(
            data["values"]
        )
    else:
        out["values"] = []
    return out
