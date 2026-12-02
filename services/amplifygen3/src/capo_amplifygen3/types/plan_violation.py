"""Generated from Smithy shape ``com.amazonaws.amplifygen3#PlanViolation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_limit_list
    import capo_amplifygen3.types.region_limit_list
    import capo_amplifygen3.types.violation_code
    import capo_amplifygen3.types.violation_resource_list


class PlanViolation(TypedDict, closed=True):
    code: "capo_amplifygen3.types.violation_code.ViolationCode"
    """<p>The code that identifies the type of violation.</p>"""
    message: NotRequired["str"]
    """<p>A human-readable description of the violation.</p>"""
    region_limits: NotRequired[
        "capo_amplifygen3.types.region_limit_list.RegionLimitList"
    ]
    """<p>The per-Region breakdown for a limit that the account exceeds under the target plan.</p>"""
    app_limits: NotRequired["capo_amplifygen3.types.app_limit_list.AppLimitList"]
    """<p>The per-app breakdown for a per-app limit that apps exceed under the target plan.</p>"""
    resources: NotRequired[
        "capo_amplifygen3.types.violation_resource_list.ViolationResourceList"
    ]
    """<p>The resources the target plan does not support.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PlanViolation) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.violation_code

    out["Code"] = capo_amplifygen3.types.violation_code.serialize_json(value["code"])
    if "message" in value:
        out["Message"] = value["message"]
    if "region_limits" in value:
        import capo_amplifygen3.types.region_limit_list

        out["RegionLimits"] = capo_amplifygen3.types.region_limit_list.serialize_json(
            value["region_limits"]
        )
    if "app_limits" in value:
        import capo_amplifygen3.types.app_limit_list

        out["AppLimits"] = capo_amplifygen3.types.app_limit_list.serialize_json(
            value["app_limits"]
        )
    if "resources" in value:
        import capo_amplifygen3.types.violation_resource_list

        out["Resources"] = (
            capo_amplifygen3.types.violation_resource_list.serialize_json(
                value["resources"]
            )
        )
    return out


def deserialize_json(data: dict) -> PlanViolation:
    out: PlanViolation = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        import capo_amplifygen3.types.violation_code

        out["code"] = capo_amplifygen3.types.violation_code.deserialize_json(
            data["Code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_amplifygen3.types.violation_code.ViolationCode", ""
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("RegionLimits") is not None:
        import capo_amplifygen3.types.region_limit_list

        out["region_limits"] = (
            capo_amplifygen3.types.region_limit_list.deserialize_json(
                data["RegionLimits"]
            )
        )
    if data.get("AppLimits") is not None:
        import capo_amplifygen3.types.app_limit_list

        out["app_limits"] = capo_amplifygen3.types.app_limit_list.deserialize_json(
            data["AppLimits"]
        )
    if data.get("Resources") is not None:
        import capo_amplifygen3.types.violation_resource_list

        out["resources"] = (
            capo_amplifygen3.types.violation_resource_list.deserialize_json(
                data["Resources"]
            )
        )
    return out
