"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#PutMetadataFlagRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_amplifyuibuilder.errors import DeserializationError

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
def serialize_json(value: PutMetadataFlagRequest) -> dict:
    out: dict = {}
    import capo_amplifyuibuilder.types.put_metadata_flag_body

    out["body"] = capo_amplifyuibuilder.types.put_metadata_flag_body.serialize_json(
        value["body"]
    )
    return out


def deserialize_json(data: dict) -> PutMetadataFlagRequest:
    out: PutMetadataFlagRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    if data.get("featureName") is not None:
        out["feature_name"] = data["featureName"]
    else:
        out["feature_name"] = ""
    if data.get("body") is not None:
        import capo_amplifyuibuilder.types.put_metadata_flag_body

        out["body"] = (
            capo_amplifyuibuilder.types.put_metadata_flag_body.deserialize_json(
                data["body"]
            )
        )
    else:
        raise DeserializationError("PutMetadataFlagRequest.body required")
    return out
