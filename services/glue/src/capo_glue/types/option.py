"""Generated from Smithy shape ``com.amazonaws.glue#Option``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.enclosed_in_string_property


class Option(TypedDict, closed=True):
    value: NotRequired[
        "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    ]
    """<p>Specifies the value of the option.</p>"""
    label: NotRequired[
        "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    ]
    """<p>Specifies the label of the option.</p>"""
    description: NotRequired[
        "capo_glue.types.enclosed_in_string_property.EnclosedInStringProperty"
    ]
    """<p>Specifies the description of the option.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Option) -> dict:
    out: dict = {}
    if "value" in value:
        out["Value"] = value["value"]
    if "label" in value:
        out["Label"] = value["label"]
    if "description" in value:
        out["Description"] = value["description"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> Option:
    out: Option = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
