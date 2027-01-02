"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteAvoidanceOptions``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_avoidance_area_list
    import capo_geo_routes.types.route_avoidance_zone_category_list
    import capo_geo_routes.types.sensitive_boolean
    import capo_geo_routes.types.truck_road_type_list


class RouteAvoidanceOptions(TypedDict, closed=True):
    areas: NotRequired[
        "capo_geo_routes.types.route_avoidance_area_list.RouteAvoidanceAreaList"
    ]
    """<p> Areas to be avoided. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    car_shuttle_trains: NotRequired[
        "capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"
    ]
    """<p> Avoid car-shuttle-trains while calculating the route. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    controlled_access_highways: NotRequired[
        "capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"
    ]
    """<p>Avoid controlled access highways while calculating the route.</p>"""
    dirt_roads: NotRequired["capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"]
    """<p> Avoid dirt roads while calculating the route. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    ferries: NotRequired["capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"]
    """<p>Avoid ferries while calculating the route.</p>"""
    seasonal_closure: NotRequired[
        "capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"
    ]
    """<p> Avoid roads that have seasonal closure while calculating the route. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    toll_roads: NotRequired["capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"]
    """<p>Avoids roads where the specified toll transponders are the only mode of payment.</p>"""
    toll_transponders: NotRequired[
        "capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"
    ]
    """<p> Avoids roads where the specified toll transponders are the only mode of payment. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    truck_road_types: NotRequired[
        "capo_geo_routes.types.truck_road_type_list.TruckRoadTypeList"
    ]
    """<p> Truck road type identifiers. <code>BK1</code> through <code>BK4</code> apply only to Sweden. <code>A2,A4,B2,B4,C,D,ET2,ET4</code> apply only to Mexico. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p> <note> <p>There are currently no other supported values as of 26th April 2024.</p> </note>"""
    tunnels: NotRequired["capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"]
    """<p> Avoid tunnels while calculating the route. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    u_turns: NotRequired["capo_geo_routes.types.sensitive_boolean.SensitiveBoolean"]
    """<p> Avoid U-turns for calculation on highways and motorways. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""
    zone_categories: NotRequired[
        "capo_geo_routes.types.route_avoidance_zone_category_list.RouteAvoidanceZoneCategoryList"
    ]
    """<p> Zone categories to be avoided. Not supported in <code>ap-southeast-1</code> and <code>ap-southeast-5</code> regions for <a href="https://docs.aws.amazon.com/location/latest/developerguide/GrabMaps.html">GrabMaps</a> customers. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RouteAvoidanceOptions) -> dict:
    out: dict = {}
    if "areas" in value:
        import capo_geo_routes.types.route_avoidance_area_list

        out["Areas"] = capo_geo_routes.types.route_avoidance_area_list._serialize_json(
            value["areas"]
        )
    if "car_shuttle_trains" in value:
        out["CarShuttleTrains"] = value["car_shuttle_trains"]
    if "controlled_access_highways" in value:
        out["ControlledAccessHighways"] = value["controlled_access_highways"]
    if "dirt_roads" in value:
        out["DirtRoads"] = value["dirt_roads"]
    if "ferries" in value:
        out["Ferries"] = value["ferries"]
    if "seasonal_closure" in value:
        out["SeasonalClosure"] = value["seasonal_closure"]
    if "toll_roads" in value:
        out["TollRoads"] = value["toll_roads"]
    if "toll_transponders" in value:
        out["TollTransponders"] = value["toll_transponders"]
    if "truck_road_types" in value:
        import capo_geo_routes.types.truck_road_type_list

        out["TruckRoadTypes"] = (
            capo_geo_routes.types.truck_road_type_list._serialize_json(
                value["truck_road_types"]
            )
        )
    if "tunnels" in value:
        out["Tunnels"] = value["tunnels"]
    if "u_turns" in value:
        out["UTurns"] = value["u_turns"]
    if "zone_categories" in value:
        import capo_geo_routes.types.route_avoidance_zone_category_list

        out["ZoneCategories"] = (
            capo_geo_routes.types.route_avoidance_zone_category_list._serialize_json(
                value["zone_categories"]
            )
        )
    return out


def _redact_sensitive(value: RouteAvoidanceOptions) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "areas" in value:
        import capo_geo_routes.types.route_avoidance_area_list

        out["areas"] = (
            capo_geo_routes.types.route_avoidance_area_list._redact_sensitive(
                value["areas"]
            )
        )
    if "car_shuttle_trains" in value:
        out["car_shuttle_trains"] = "*** Sensitive Data Redacted ***"
    if "controlled_access_highways" in value:
        out["controlled_access_highways"] = "*** Sensitive Data Redacted ***"
    if "dirt_roads" in value:
        out["dirt_roads"] = "*** Sensitive Data Redacted ***"
    if "ferries" in value:
        out["ferries"] = "*** Sensitive Data Redacted ***"
    if "seasonal_closure" in value:
        out["seasonal_closure"] = "*** Sensitive Data Redacted ***"
    if "toll_roads" in value:
        out["toll_roads"] = "*** Sensitive Data Redacted ***"
    if "toll_transponders" in value:
        out["toll_transponders"] = "*** Sensitive Data Redacted ***"
    if "truck_road_types" in value:
        import capo_geo_routes.types.truck_road_type_list

        out["truck_road_types"] = (
            capo_geo_routes.types.truck_road_type_list._redact_sensitive(
                value["truck_road_types"]
            )
        )
    if "tunnels" in value:
        out["tunnels"] = "*** Sensitive Data Redacted ***"
    if "u_turns" in value:
        out["u_turns"] = "*** Sensitive Data Redacted ***"
    if "zone_categories" in value:
        import capo_geo_routes.types.route_avoidance_zone_category_list

        out["zone_categories"] = (
            capo_geo_routes.types.route_avoidance_zone_category_list._redact_sensitive(
                value["zone_categories"]
            )
        )
    return out
