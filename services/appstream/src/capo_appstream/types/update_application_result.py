"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateApplicationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.application


class UpdateApplicationResult(TypedDict, closed=True):
    application: NotRequired["capo_appstream.types.application.Application"]
    """<p>The application.</p>"""


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: dict) -> UpdateApplicationResult:
    out: UpdateApplicationResult = {}  # type: ignore[typeddict-item]
    if data.get("Application") is not None:
        import capo_appstream.types.application

        out["application"] = capo_appstream.types.application.deserialize_aws_json_1_1(
            data["Application"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: dict) -> UpdateApplicationResult:
    out: UpdateApplicationResult = {}  # type: ignore[typeddict-item]
    if data.get("Application") is not None:
        import capo_appstream.types.application

        out["application"] = capo_appstream.types.application.deserialize_cbor(
            data["Application"]
        )
    return out
