"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteFerryNotice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_ferry_notice_code
    import capo_geo_routes.types.route_notice_impact


class RouteFerryNotice(TypedDict, closed=True):
    code: "capo_geo_routes.types.route_ferry_notice_code.RouteFerryNoticeCode"
    """<p>Code corresponding to the issue.</p>"""
    impact: NotRequired["capo_geo_routes.types.route_notice_impact.RouteNoticeImpact"]
    """<p>Impact corresponding to the issue. While Low impact notices can be safely ignored, High impact notices must be evaluated further to determine the impact.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteFerryNotice:
    out: RouteFerryNotice = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_geo_routes.types.route_ferry_notice_code

        out["code"] = capo_geo_routes.types.route_ferry_notice_code._deserialize_json(
            data["Code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_geo_routes.types.route_ferry_notice_code.RouteFerryNoticeCode", ""
        )
    if data.get("Impact") is not None:
        import capo_geo_routes.types.route_notice_impact

        out["impact"] = capo_geo_routes.types.route_notice_impact._deserialize_json(
            data["Impact"]
        )
    return out
