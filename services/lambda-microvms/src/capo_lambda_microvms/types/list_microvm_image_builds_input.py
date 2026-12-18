"""Generated from Smithy shape ``com.amazonaws.lambdamicrovms#ListMicrovmImageBuildsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lambda_microvms.types.architecture
    import capo_lambda_microvms.types.chipset
    import capo_lambda_microvms.types.microvm_image_identifier
    import capo_lambda_microvms.types.non_blank_string
    import capo_lambda_microvms.types.string


class ListMicrovmImageBuildsInput(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single call.</p>"""
    next_token: NotRequired["capo_lambda_microvms.types.string.String"]
    """<p>The pagination token from a previous call. Use this token to retrieve the next page of results.</p>"""
    image_identifier: (
        "capo_lambda_microvms.types.microvm_image_identifier.MicrovmImageIdentifier"
    )
    """<p>The unique identifier (ARN or ID) of the MicroVM image.</p>"""
    image_version: "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    """<p>The version of the MicroVM image to list builds for.</p>"""
    architecture: NotRequired["capo_lambda_microvms.types.architecture.Architecture"]
    """<p>Filters builds by target CPU architecture.</p>"""
    chipset: NotRequired["capo_lambda_microvms.types.chipset.Chipset"]
    """<p>Filters builds by target chipset.</p>"""
    chipset_generation: NotRequired[
        "capo_lambda_microvms.types.non_blank_string.NonBlankString"
    ]
    """<p>Filters builds by target chipset generation.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListMicrovmImageBuildsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListMicrovmImageBuildsInput:
    out: ListMicrovmImageBuildsInput = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("imageIdentifier") is not None:
        out["image_identifier"] = data["imageIdentifier"]
    else:
        out["image_identifier"] = ""
    if data.get("imageVersion") is not None:
        out["image_version"] = data["imageVersion"]
    else:
        out["image_version"] = ""
    if data.get("architecture") is not None:
        import capo_lambda_microvms.types.architecture

        out["architecture"] = capo_lambda_microvms.types.architecture.deserialize_json(
            data["architecture"]
        )
    if data.get("chipset") is not None:
        import capo_lambda_microvms.types.chipset

        out["chipset"] = capo_lambda_microvms.types.chipset.deserialize_json(
            data["chipset"]
        )
    if data.get("chipsetGeneration") is not None:
        out["chipset_generation"] = data["chipsetGeneration"]
    return out
