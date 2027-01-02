"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#PutMetadataFlagRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.put_metadata_flag_body


class PutMetadataFlagRequest(TypedDict, closed=True):
    app_id: "str"
    """<p>The unique ID for the Amplify app.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is part of the Amplify app.</p>"""
    feature_name: "str"
    """<p>The name of the feature associated with the metadata.</p>"""
    body: "capo_amplifyuibuilder.types.put_metadata_flag_body.PutMetadataFlagBody"
    """<p>The metadata information to store.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutMetadataFlagRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.put_metadata_flag_body

    out["body"] = capo_amplifyuibuilder.types.put_metadata_flag_body._serialize_json(
        value["body"]
    )
    return out
