"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTaxiNotice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_notice_impact
    import capo_geo_routes.types.route_taxi_notice_code


class RouteTaxiNotice(TypedDict, closed=True):
    code: "capo_geo_routes.types.route_taxi_notice_code.RouteTaxiNoticeCode"
    """<p>Code corresponding to the issue.</p>"""
    impact: NotRequired["capo_geo_routes.types.route_notice_impact.RouteNoticeImpact"]
    """<p>Impact corresponding to the issue. While Low impact notices can be safely ignored, High impact notices must be evaluated further to determine the impact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteTaxiNotice:
    out: RouteTaxiNotice = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_geo_routes.types.route_taxi_notice_code

        out["code"] = capo_geo_routes.types.route_taxi_notice_code._deserialize_json(
            data["Code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_geo_routes.types.route_taxi_notice_code.RouteTaxiNoticeCode", ""
        )
    if data.get("Impact") is not None:
        import capo_geo_routes.types.route_notice_impact

        out["impact"] = capo_geo_routes.types.route_notice_impact._deserialize_json(
            data["Impact"]
        )
    return out
