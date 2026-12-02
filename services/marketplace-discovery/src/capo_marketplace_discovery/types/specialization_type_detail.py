"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SpecializationTypeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string
    import capo_marketplace_discovery.types.specialization_type


class SpecializationTypeDetail(TypedDict, closed=True):
    specialization_type: (
        "capo_marketplace_discovery.types.specialization_type.SpecializationType"
    )
    """<p>The specialization type.</p>"""
    display_name: "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
    """<p>The name of the specialization type displayed to you.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SpecializationTypeDetail) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.specialization_type

    out["specializationType"] = (
        capo_marketplace_discovery.types.specialization_type.serialize_json(
            value["specialization_type"]
        )
    )
    out["displayName"] = value["display_name"]
    return out


def deserialize_json(data: dict) -> SpecializationTypeDetail:
    out: SpecializationTypeDetail = {}  # type: ignore[typeddict-item]
    if data.get("specializationType") is not None:
        import capo_marketplace_discovery.types.specialization_type

        out["specialization_type"] = (
            capo_marketplace_discovery.types.specialization_type.deserialize_json(
                data["specializationType"]
            )
        )
    else:
        import typing

        out["specialization_type"] = typing.cast(
            "capo_marketplace_discovery.types.specialization_type.SpecializationType",
            "",
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    else:
        out["display_name"] = ""
    return out
