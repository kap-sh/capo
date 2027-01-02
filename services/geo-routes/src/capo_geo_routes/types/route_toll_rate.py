"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTollRate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_geo_routes.errors import DeserializationError

if TYPE_CHECKING:
    import capo_geo_routes.types.route_toll_pass
    import capo_geo_routes.types.route_toll_payment_method_list
    import capo_geo_routes.types.route_toll_price
    import capo_geo_routes.types.route_transponder_list
    import capo_geo_routes.types.sensitive_string

RouteTollRate = TypedDict(
    "RouteTollRate",
    {
        "applicable_times": NotRequired[
            "capo_geo_routes.types.sensitive_string.SensitiveString"
        ],
        "converted_price": NotRequired[
            "capo_geo_routes.types.route_toll_price.RouteTollPrice"
        ],
        "id": "capo_geo_routes.types.sensitive_string.SensitiveString",
        "local_price": "capo_geo_routes.types.route_toll_price.RouteTollPrice",
        "name": "capo_geo_routes.types.sensitive_string.SensitiveString",
        "pass": NotRequired["capo_geo_routes.types.route_toll_pass.RouteTollPass"],
        "payment_methods": "capo_geo_routes.types.route_toll_payment_method_list.RouteTollPaymentMethodList",
        "transponders": "capo_geo_routes.types.route_transponder_list.RouteTransponderList",
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteTollRate:
    out: RouteTollRate = {}  # type: ignore[typeddict-item]
    if data.get("ApplicableTimes") is not None:
        out["applicable_times"] = data["ApplicableTimes"]
    if data.get("ConvertedPrice") is not None:
        import capo_geo_routes.types.route_toll_price

        out["converted_price"] = (
            capo_geo_routes.types.route_toll_price._deserialize_json(
                data["ConvertedPrice"]
            )
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("LocalPrice") is not None:
        import capo_geo_routes.types.route_toll_price

        out["local_price"] = capo_geo_routes.types.route_toll_price._deserialize_json(
            data["LocalPrice"]
        )
    else:
        raise DeserializationError("RouteTollRate.local_price required")
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Pass") is not None:
        import capo_geo_routes.types.route_toll_pass

        out["pass"] = capo_geo_routes.types.route_toll_pass._deserialize_json(
            data["Pass"]
        )
    if data.get("PaymentMethods") is not None:
        import capo_geo_routes.types.route_toll_payment_method_list

        out["payment_methods"] = (
            capo_geo_routes.types.route_toll_payment_method_list._deserialize_json(
                data["PaymentMethods"]
            )
        )
    else:
        out["payment_methods"] = []
    if data.get("Transponders") is not None:
        import capo_geo_routes.types.route_transponder_list

        out["transponders"] = (
            capo_geo_routes.types.route_transponder_list._deserialize_json(
                data["Transponders"]
            )
        )
    else:
        out["transponders"] = []
    return out


def _redact_sensitive(value: RouteTollRate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "applicable_times" in value:
        out["applicable_times"] = "*** Sensitive Data Redacted ***"
    if "converted_price" in value:
        import capo_geo_routes.types.route_toll_price

        out["converted_price"] = (
            capo_geo_routes.types.route_toll_price._redact_sensitive(
                value["converted_price"]
            )
        )
    if "id" in value:
        out["id"] = "*** Sensitive Data Redacted ***"
    if "local_price" in value:
        import capo_geo_routes.types.route_toll_price

        out["local_price"] = capo_geo_routes.types.route_toll_price._redact_sensitive(
            value["local_price"]
        )
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "pass" in value:
        import capo_geo_routes.types.route_toll_pass

        out["pass"] = capo_geo_routes.types.route_toll_pass._redact_sensitive(
            value["pass"]
        )
    if "payment_methods" in value:
        import capo_geo_routes.types.route_toll_payment_method_list

        out["payment_methods"] = (
            capo_geo_routes.types.route_toll_payment_method_list._redact_sensitive(
                value["payment_methods"]
            )
        )
    if "transponders" in value:
        import capo_geo_routes.types.route_transponder_list

        out["transponders"] = (
            capo_geo_routes.types.route_transponder_list._redact_sensitive(
                value["transponders"]
            )
        )
    return out
