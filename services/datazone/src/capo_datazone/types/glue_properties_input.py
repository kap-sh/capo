"""Generated from Smithy shape ``com.amazonaws.datazone#GluePropertiesInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.glue_connection_input


class GluePropertiesInput(TypedDict, closed=True):
    glue_connection_input: NotRequired[
        "capo_datazone.types.glue_connection_input.GlueConnectionInput"
    ]
    """<p>The Amazon Web Services Glue connection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GluePropertiesInput) -> dict:
    out: dict = {}
    if "glue_connection_input" in value:
        import capo_datazone.types.glue_connection_input

        out["glueConnectionInput"] = (
            capo_datazone.types.glue_connection_input._serialize_json(
                value["glue_connection_input"]
            )
        )
    return out


def _redact_sensitive(value: GluePropertiesInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "glue_connection_input" in value:
        import capo_datazone.types.glue_connection_input

        out["glue_connection_input"] = (
            capo_datazone.types.glue_connection_input._redact_sensitive(
                value["glue_connection_input"]
            )
        )
    return out
