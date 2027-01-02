"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#FormInputBindingPropertiesValueProperties``."""

from typing_extensions import NotRequired, TypedDict


class FormInputBindingPropertiesValueProperties(TypedDict, closed=True):
    model: NotRequired["str"]
    """<p>An Amplify DataStore model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FormInputBindingPropertiesValueProperties) -> dict:
    out: dict = {}
    if "model" in value:
        out["model"] = value["model"]
    return out


def _deserialize_json(data: dict) -> FormInputBindingPropertiesValueProperties:
    out: FormInputBindingPropertiesValueProperties = {}  # type: ignore[typeddict-item]
    if data.get("model") is not None:
        out["model"] = data["model"]
    return out
