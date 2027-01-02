"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTaxiLegDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_geo_routes.errors import DeserializationError

if TYPE_CHECKING:
    import capo_geo_routes.types.route_attribution_list
    import capo_geo_routes.types.route_taxi_after_travel_step_list
    import capo_geo_routes.types.route_taxi_agency
    import capo_geo_routes.types.route_taxi_arrival
    import capo_geo_routes.types.route_taxi_before_travel_step_list
    import capo_geo_routes.types.route_taxi_departure
    import capo_geo_routes.types.route_taxi_notice_list
    import capo_geo_routes.types.route_taxi_summary
    import capo_geo_routes.types.route_taxi_transport_mode_details
    import capo_geo_routes.types.route_taxi_travel_step_list
    import capo_geo_routes.types.route_web_link_list


class RouteTaxiLegDetails(TypedDict, closed=True):
    after_travel_steps: "capo_geo_routes.types.route_taxi_after_travel_step_list.RouteTaxiAfterTravelStepList"
    """<p>Steps of a leg that must be performed after the travel portion of the leg.</p>"""
    agency: "capo_geo_routes.types.route_taxi_agency.RouteTaxiAgency"
    """<p>Details about the taxi agency.</p>"""
    arrival: "capo_geo_routes.types.route_taxi_arrival.RouteTaxiArrival"
    """<p>Details corresponding to the arrival for the leg.</p>"""
    attributions: "capo_geo_routes.types.route_attribution_list.RouteAttributionList"
    """<p>List of required attributions to display.</p>"""
    before_travel_steps: "capo_geo_routes.types.route_taxi_before_travel_step_list.RouteTaxiBeforeTravelStepList"
    """<p>Steps of a leg that must be performed before the travel portion of the leg.</p>"""
    booking_web_links: "capo_geo_routes.types.route_web_link_list.RouteWebLinkList"
    """<p>Web links to external ticket booking services for the taxi.</p>"""
    departure: "capo_geo_routes.types.route_taxi_departure.RouteTaxiDeparture"
    """<p>Details corresponding to the departure for the leg.</p>"""
    notices: "capo_geo_routes.types.route_taxi_notice_list.RouteTaxiNoticeList"
    """<p>List of notices that indicate issues that occurred during route calculation.</p>"""
    summary: NotRequired["capo_geo_routes.types.route_taxi_summary.RouteTaxiSummary"]
    """<p>Summary of the taxi leg.</p>"""
    transport: "capo_geo_routes.types.route_taxi_transport_mode_details.RouteTaxiTransportModeDetails"
    """<p>Transport mode details for the taxi leg.</p>"""
    travel_steps: (
        "capo_geo_routes.types.route_taxi_travel_step_list.RouteTaxiTravelStepList"
    )
    """<p>Steps of a leg that must be performed during the travel portion of the leg.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteTaxiLegDetails:
    out: RouteTaxiLegDetails = {}  # type: ignore[typeddict-item]
    if data.get("AfterTravelSteps") is not None:
        import capo_geo_routes.types.route_taxi_after_travel_step_list

        out["after_travel_steps"] = (
            capo_geo_routes.types.route_taxi_after_travel_step_list._deserialize_json(
                data["AfterTravelSteps"]
            )
        )
    else:
        out["after_travel_steps"] = []
    if data.get("Agency") is not None:
        import capo_geo_routes.types.route_taxi_agency

        out["agency"] = capo_geo_routes.types.route_taxi_agency._deserialize_json(
            data["Agency"]
        )
    else:
        raise DeserializationError("RouteTaxiLegDetails.agency required")
    if data.get("Arrival") is not None:
        import capo_geo_routes.types.route_taxi_arrival

        out["arrival"] = capo_geo_routes.types.route_taxi_arrival._deserialize_json(
            data["Arrival"]
        )
    else:
        raise DeserializationError("RouteTaxiLegDetails.arrival required")
    if data.get("Attributions") is not None:
        import capo_geo_routes.types.route_attribution_list

        out["attributions"] = (
            capo_geo_routes.types.route_attribution_list._deserialize_json(
                data["Attributions"]
            )
        )
    else:
        out["attributions"] = []
    if data.get("BeforeTravelSteps") is not None:
        import capo_geo_routes.types.route_taxi_before_travel_step_list

        out["before_travel_steps"] = (
            capo_geo_routes.types.route_taxi_before_travel_step_list._deserialize_json(
                data["BeforeTravelSteps"]
            )
        )
    else:
        out["before_travel_steps"] = []
    if data.get("BookingWebLinks") is not None:
        import capo_geo_routes.types.route_web_link_list

        out["booking_web_links"] = (
            capo_geo_routes.types.route_web_link_list._deserialize_json(
                data["BookingWebLinks"]
            )
        )
    else:
        out["booking_web_links"] = []
    if data.get("Departure") is not None:
        import capo_geo_routes.types.route_taxi_departure

        out["departure"] = capo_geo_routes.types.route_taxi_departure._deserialize_json(
            data["Departure"]
        )
    else:
        raise DeserializationError("RouteTaxiLegDetails.departure required")
    if data.get("Notices") is not None:
        import capo_geo_routes.types.route_taxi_notice_list

        out["notices"] = capo_geo_routes.types.route_taxi_notice_list._deserialize_json(
            data["Notices"]
        )
    else:
        out["notices"] = []
    if data.get("Summary") is not None:
        import capo_geo_routes.types.route_taxi_summary

        out["summary"] = capo_geo_routes.types.route_taxi_summary._deserialize_json(
            data["Summary"]
        )
    if data.get("Transport") is not None:
        import capo_geo_routes.types.route_taxi_transport_mode_details

        out["transport"] = (
            capo_geo_routes.types.route_taxi_transport_mode_details._deserialize_json(
                data["Transport"]
            )
        )
    else:
        raise DeserializationError("RouteTaxiLegDetails.transport required")
    if data.get("TravelSteps") is not None:
        import capo_geo_routes.types.route_taxi_travel_step_list

        out["travel_steps"] = (
            capo_geo_routes.types.route_taxi_travel_step_list._deserialize_json(
                data["TravelSteps"]
            )
        )
    else:
        out["travel_steps"] = []
    return out


def _redact_sensitive(value: RouteTaxiLegDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "after_travel_steps" in value:
        import capo_geo_routes.types.route_taxi_after_travel_step_list

        out["after_travel_steps"] = (
            capo_geo_routes.types.route_taxi_after_travel_step_list._redact_sensitive(
                value["after_travel_steps"]
            )
        )
    if "agency" in value:
        import capo_geo_routes.types.route_taxi_agency

        out["agency"] = capo_geo_routes.types.route_taxi_agency._redact_sensitive(
            value["agency"]
        )
    if "arrival" in value:
        import capo_geo_routes.types.route_taxi_arrival

        out["arrival"] = capo_geo_routes.types.route_taxi_arrival._redact_sensitive(
            value["arrival"]
        )
    if "attributions" in value:
        import capo_geo_routes.types.route_attribution_list

        out["attributions"] = (
            capo_geo_routes.types.route_attribution_list._redact_sensitive(
                value["attributions"]
            )
        )
    if "before_travel_steps" in value:
        import capo_geo_routes.types.route_taxi_before_travel_step_list

        out["before_travel_steps"] = (
            capo_geo_routes.types.route_taxi_before_travel_step_list._redact_sensitive(
                value["before_travel_steps"]
            )
        )
    if "booking_web_links" in value:
        import capo_geo_routes.types.route_web_link_list

        out["booking_web_links"] = (
            capo_geo_routes.types.route_web_link_list._redact_sensitive(
                value["booking_web_links"]
            )
        )
    if "departure" in value:
        import capo_geo_routes.types.route_taxi_departure

        out["departure"] = capo_geo_routes.types.route_taxi_departure._redact_sensitive(
            value["departure"]
        )
    if "summary" in value:
        import capo_geo_routes.types.route_taxi_summary

        out["summary"] = capo_geo_routes.types.route_taxi_summary._redact_sensitive(
            value["summary"]
        )
    if "transport" in value:
        import capo_geo_routes.types.route_taxi_transport_mode_details

        out["transport"] = (
            capo_geo_routes.types.route_taxi_transport_mode_details._redact_sensitive(
                value["transport"]
            )
        )
    if "travel_steps" in value:
        import capo_geo_routes.types.route_taxi_travel_step_list

        out["travel_steps"] = (
            capo_geo_routes.types.route_taxi_travel_step_list._redact_sensitive(
                value["travel_steps"]
            )
        )
    return out
