"""Generated from Smithy shape ``com.amazonaws.schemas#GetCodeBindingSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_schemas.types.__string


class GetCodeBindingSourceRequest(TypedDict, closed=True):
    language: "capo_schemas.types.__string.__string"
    """<p>The language of the code binding.</p>"""
    registry_name: "capo_schemas.types.__string.__string"
    """<p>The name of the registry.</p>"""
    schema_name: "capo_schemas.types.__string.__string"
    """<p>The name of the schema.</p>"""
    schema_version: NotRequired["capo_schemas.types.__string.__string"]
    """<p>Specifying this limits the results to only this schema version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCodeBindingSourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCodeBindingSourceRequest:
    out: GetCodeBindingSourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("Language") is not None:
        out["language"] = data["Language"]
    else:
        out["language"] = ""
    if data.get("RegistryName") is not None:
        out["registry_name"] = data["RegistryName"]
    else:
        out["registry_name"] = ""
    if data.get("SchemaName") is not None:
        out["schema_name"] = data["SchemaName"]
    else:
        out["schema_name"] = ""
    if data.get("SchemaVersion") is not None:
        out["schema_version"] = data["SchemaVersion"]
    return out
