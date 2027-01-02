"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTollPassValidityPeriod``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_toll_pass_validity_period_type
    import capo_geo_routes.types.sensitive_integer


class RouteTollPassValidityPeriod(TypedDict, closed=True):
    period: "capo_geo_routes.types.route_toll_pass_validity_period_type.RouteTollPassValidityPeriodType"
    """<p>Validity period.</p>"""
    period_count: NotRequired[
        "capo_geo_routes.types.sensitive_integer.SensitiveInteger"
    ]
    """<p>Counts for the validity period.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteTollPassValidityPeriod:
    out: RouteTollPassValidityPeriod = {}  # type: ignore[typeddict-item]
    if data.get("Period") is not None:
        import capo_geo_routes.types.route_toll_pass_validity_period_type

        out["period"] = (
            capo_geo_routes.types.route_toll_pass_validity_period_type._deserialize_json(
                data["Period"]
            )
        )
    else:
        import typing

        out["period"] = typing.cast(
            "capo_geo_routes.types.route_toll_pass_validity_period_type.RouteTollPassValidityPeriodType",
            "",
        )
    if data.get("PeriodCount") is not None:
        out["period_count"] = data["PeriodCount"]
    return out


def _redact_sensitive(value: RouteTollPassValidityPeriod) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "period" in value:
        out["period"] = "*** Sensitive Data Redacted ***"
    if "period_count" in value:
        out["period_count"] = "*** Sensitive Data Redacted ***"
    return out
