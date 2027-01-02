"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#OutputResolutionStackInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.predefined_resolution
    import capo_sagemaker_geospatial.types.user_defined


class OutputResolutionStackInput(TypedDict, closed=True):
    predefined: NotRequired[
        "capo_sagemaker_geospatial.types.predefined_resolution.PredefinedResolution"
    ]
    """<p>A string value representing Predefined Output Resolution for a stacking operation. Allowed values are <code>HIGHEST</code>, <code>LOWEST</code>, and <code>AVERAGE</code>.</p>"""
    user_defined: NotRequired[
        "capo_sagemaker_geospatial.types.user_defined.UserDefined"
    ]
    """<p>The structure representing User Output Resolution for a Stacking operation defined as a value and unit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputResolutionStackInput) -> dict:
    out: dict = {}
    if "predefined" in value:
        out["Predefined"] = value["predefined"]
    if "user_defined" in value:
        import capo_sagemaker_geospatial.types.user_defined

        out["UserDefined"] = (
            capo_sagemaker_geospatial.types.user_defined._serialize_json(
                value["user_defined"]
            )
        )
    return out


def _deserialize_json(data: dict) -> OutputResolutionStackInput:
    out: OutputResolutionStackInput = {}  # type: ignore[typeddict-item]
    if data.get("Predefined") is not None:
        out["predefined"] = data["Predefined"]
    if data.get("UserDefined") is not None:
        import capo_sagemaker_geospatial.types.user_defined

        out["user_defined"] = (
            capo_sagemaker_geospatial.types.user_defined._deserialize_json(
                data["UserDefined"]
            )
        )
    return out
