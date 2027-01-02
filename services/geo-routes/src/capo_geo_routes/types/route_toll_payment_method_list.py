"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTollPaymentMethodList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_toll_payment_method

RouteTollPaymentMethodList: TypeAlias = list[
    "capo_geo_routes.types.route_toll_payment_method.RouteTollPaymentMethod"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RouteTollPaymentMethodList:
    import capo_geo_routes.types.route_toll_payment_method

    out: RouteTollPaymentMethodList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_geo_routes.types.route_toll_payment_method._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteTollPaymentMethodList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
