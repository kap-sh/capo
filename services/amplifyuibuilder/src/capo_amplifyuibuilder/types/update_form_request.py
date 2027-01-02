"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#UpdateFormRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.update_form_data
    import capo_amplifyuibuilder.types.uuid


class UpdateFormRequest(TypedDict, closed=True):
    app_id: "str"
    """<p>The unique ID for the Amplify app.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is part of the Amplify app.</p>"""
    id: "capo_amplifyuibuilder.types.uuid.Uuid"
    """<p>The unique ID for the form.</p>"""
    client_token: NotRequired["str"]
    """<p>The unique client token.</p>"""
    updated_form: "capo_amplifyuibuilder.types.update_form_data.UpdateFormData"
    """<p>The request accepts the following data in JSON format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateFormRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.update_form_data

    out["updatedForm"] = capo_amplifyuibuilder.types.update_form_data._serialize_json(
        value["updated_form"]
    )
    return out
