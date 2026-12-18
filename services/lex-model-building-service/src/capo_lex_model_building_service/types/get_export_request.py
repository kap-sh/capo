"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.export_type
    import capo_lex_model_building_service.types.name
    import capo_lex_model_building_service.types.numerical_version
    import capo_lex_model_building_service.types.resource_type


class GetExportRequest(TypedDict, closed=True):
    name: "capo_lex_model_building_service.types.name.Name"
    """<p>The name of the bot to export.</p>"""
    version: "capo_lex_model_building_service.types.numerical_version.NumericalVersion"
    """<p>The version of the bot to export.</p>"""
    resource_type: "capo_lex_model_building_service.types.resource_type.ResourceType"
    """<p>The type of resource to export. </p>"""
    export_type: "capo_lex_model_building_service.types.export_type.ExportType"
    """<p>The format of the exported data.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetExportRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetExportRequest:
    out: GetExportRequest = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("version") is not None:
        out["version"] = data["version"]
    else:
        out["version"] = ""
    if data.get("resourceType") is not None:
        import capo_lex_model_building_service.types.resource_type

        out["resource_type"] = (
            capo_lex_model_building_service.types.resource_type.deserialize_json(
                data["resourceType"]
            )
        )
    else:
        import typing

        out["resource_type"] = typing.cast(
            "capo_lex_model_building_service.types.resource_type.ResourceType", ""
        )
    if data.get("exportType") is not None:
        import capo_lex_model_building_service.types.export_type

        out["export_type"] = (
            capo_lex_model_building_service.types.export_type.deserialize_json(
                data["exportType"]
            )
        )
    else:
        import typing

        out["export_type"] = typing.cast(
            "capo_lex_model_building_service.types.export_type.ExportType", ""
        )
    return out
