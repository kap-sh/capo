"""Generated from Smithy shape ``com.amazonaws.acm#RegionalScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.region_list
    import capo_acm.types.regional_scope_mode


class RegionalScope(TypedDict, closed=True):
    mode: "capo_acm.types.regional_scope_mode.RegionalScopeMode"
    """How the Regions list is applied."""
    regions: NotRequired["capo_acm.types.region_list.RegionList"]
    """The Regions to include or exclude. Required when Mode is INCLUDE or EXCLUDE, and not allowed when Mode is ALL_REGIONS."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegionalScope) -> dict:
    out: dict = {}
    import capo_acm.types.regional_scope_mode

    out["Mode"] = capo_acm.types.regional_scope_mode._serialize_aws_json_1_1(
        value["mode"]
    )
    if "regions" in value:
        import capo_acm.types.region_list

        out["Regions"] = capo_acm.types.region_list._serialize_aws_json_1_1(
            value["regions"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RegionalScope:
    out: RegionalScope = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_acm.types.regional_scope_mode

        out["mode"] = capo_acm.types.regional_scope_mode._deserialize_aws_json_1_1(
            data["Mode"]
        )
    else:
        import typing

        out["mode"] = typing.cast(
            "capo_acm.types.regional_scope_mode.RegionalScopeMode", ""
        )
    if data.get("Regions") is not None:
        import capo_acm.types.region_list

        out["regions"] = capo_acm.types.region_list._deserialize_aws_json_1_1(
            data["Regions"]
        )
    return out
