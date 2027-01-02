"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#OutputResolutionResamplingInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_sagemaker_geospatial.errors import DeserializationError

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.user_defined


class OutputResolutionResamplingInput(TypedDict, closed=True):
    user_defined: "capo_sagemaker_geospatial.types.user_defined.UserDefined"
    """<p>User Defined Resolution for the output of Resampling operation defined by value and unit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputResolutionResamplingInput) -> dict:
    out: dict = {}
    import capo_sagemaker_geospatial.types.user_defined

    out["UserDefined"] = capo_sagemaker_geospatial.types.user_defined._serialize_json(
        value["user_defined"]
    )
    return out


def _deserialize_json(data: dict) -> OutputResolutionResamplingInput:
    out: OutputResolutionResamplingInput = {}  # type: ignore[typeddict-item]
    if data.get("UserDefined") is not None:
        import capo_sagemaker_geospatial.types.user_defined

        out["user_defined"] = (
            capo_sagemaker_geospatial.types.user_defined._deserialize_json(
                data["UserDefined"]
            )
        )
    else:
        raise DeserializationError(
            "OutputResolutionResamplingInput.user_defined required"
        )
    return out
