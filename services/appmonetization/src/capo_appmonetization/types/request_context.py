"""Generated from Smithy shape ``com.amazonaws.appmonetization#RequestContext``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.customer_type_description_map
    import capo_appmonetization.types.sensitive_assumption_text
    import capo_appmonetization.types.usage_source_map


class RequestContext(TypedDict, closed=True):
    non_aws_costs_note: NotRequired[
        "capo_appmonetization.types.sensitive_assumption_text.SensitiveAssumptionText"
    ]
    """The developer's note on non-AWS costs. Absent: the rendered text says none were found (and names any `costs.unknown` items)."""
    value_basis: NotRequired[
        "capo_appmonetization.types.sensitive_assumption_text.SensitiveAssumptionText"
    ]
    """How the value figures (`minutesSaved`, `moneySaved` or `valuePerUse`, and `valueShare`) were worked out, for example "drafting a reply by hand takes about 10 minutes". Shown on the Value row of `summary`, and with the value inputs in `details`. Absent: not shown."""
    expected_users_basis: NotRequired[
        "capo_appmonetization.types.sensitive_assumption_text.SensitiveAssumptionText"
    ]
    """Where `market.expectedUsers` came from. Absent: the rendered text labels it a rough guess from the app's category."""
    usage_sources: NotRequired[
        "capo_appmonetization.types.usage_source_map.UsageSourceMap"
    ]
    """Whether each action's `typicalMonthlyUsage` is an estimate or was measured on a deployed app (the last 30 days' average per active user), by action name. Absent for an action: ESTIMATE."""
    customer_type_descriptions: NotRequired[
        "capo_appmonetization.types.customer_type_description_map.CustomerTypeDescriptionMap"
    ]
    """One line on who each customer type is, by `market.customerTypes` name. Absent for a type: only its name is shown."""


# --- restJson1 ser/de ---
def serialize_json(value: RequestContext) -> dict:
    out: dict = {}
    if "non_aws_costs_note" in value:
        out["nonAwsCostsNote"] = value["non_aws_costs_note"]
    if "value_basis" in value:
        out["valueBasis"] = value["value_basis"]
    if "expected_users_basis" in value:
        out["expectedUsersBasis"] = value["expected_users_basis"]
    if "usage_sources" in value:
        import capo_appmonetization.types.usage_source_map

        out["usageSources"] = (
            capo_appmonetization.types.usage_source_map.serialize_json(
                value["usage_sources"]
            )
        )
    if "customer_type_descriptions" in value:
        import capo_appmonetization.types.customer_type_description_map

        out["customerTypeDescriptions"] = (
            capo_appmonetization.types.customer_type_description_map.serialize_json(
                value["customer_type_descriptions"]
            )
        )
    return out


def deserialize_json(data: dict) -> RequestContext:
    out: RequestContext = {}  # type: ignore[typeddict-item]
    if data.get("nonAwsCostsNote") is not None:
        out["non_aws_costs_note"] = data["nonAwsCostsNote"]
    if data.get("valueBasis") is not None:
        out["value_basis"] = data["valueBasis"]
    if data.get("expectedUsersBasis") is not None:
        out["expected_users_basis"] = data["expectedUsersBasis"]
    if data.get("usageSources") is not None:
        import capo_appmonetization.types.usage_source_map

        out["usage_sources"] = (
            capo_appmonetization.types.usage_source_map.deserialize_json(
                data["usageSources"]
            )
        )
    if data.get("customerTypeDescriptions") is not None:
        import capo_appmonetization.types.customer_type_description_map

        out["customer_type_descriptions"] = (
            capo_appmonetization.types.customer_type_description_map.deserialize_json(
                data["customerTypeDescriptions"]
            )
        )
    return out
