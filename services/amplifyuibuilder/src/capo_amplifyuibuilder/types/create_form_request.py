"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#CreateFormRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.create_form_data


class CreateFormRequest(TypedDict, closed=True):
    app_id: "str"
    """<p>The unique ID of the Amplify app to associate with the form.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is a part of the Amplify app.</p>"""
    client_token: NotRequired["str"]
    """<p>The unique client token.</p>"""
    form_to_create: "capo_amplifyuibuilder.types.create_form_data.CreateFormData"
    """<p>Represents the configuration of the form to create.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateFormRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.create_form_data

    out["formToCreate"] = capo_amplifyuibuilder.types.create_form_data._serialize_json(
        value["form_to_create"]
    )
    return out
