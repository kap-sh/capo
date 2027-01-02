"""Generated from Smithy shape ``com.amazonaws.appstream#EntitledApplication``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.string


class EntitledApplication(TypedDict, closed=True):
    application_identifier: NotRequired["capo_appstream.types.string.String"]
    """<p>The identifier of the application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EntitledApplication:
    out: EntitledApplication = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationIdentifier") is not None:
        out["application_identifier"] = data["ApplicationIdentifier"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> EntitledApplication:
    out: EntitledApplication = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationIdentifier") is not None:
        out["application_identifier"] = data["ApplicationIdentifier"]
    return out
