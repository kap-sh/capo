"""Generated from Smithy shape ``com.amazonaws.apiportal#Preview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.portal_status_exception
    import capo_apiportal.types.preview_status


class Preview(TypedDict, closed=True):
    preview_status: "capo_apiportal.types.preview_status.PreviewStatus"
    """The status of the preview."""
    status_exception: NotRequired[
        "capo_apiportal.types.portal_status_exception.PortalStatusException"
    ]
    preview_url: NotRequired["str"]
    """The URL to view the preview. Present when `previewStatus` is `PREVIEW_READY`."""


# --- restJson1 ser/de ---
def serialize_json(value: Preview) -> dict:
    out: dict = {}
    import capo_apiportal.types.preview_status

    out["previewStatus"] = capo_apiportal.types.preview_status.serialize_json(
        value["preview_status"]
    )
    if "status_exception" in value:
        import capo_apiportal.types.portal_status_exception

        out["statusException"] = (
            capo_apiportal.types.portal_status_exception.serialize_json(
                value["status_exception"]
            )
        )
    if "preview_url" in value:
        out["previewUrl"] = value["preview_url"]
    return out


def deserialize_json(data: dict) -> Preview:
    out: Preview = {}  # type: ignore[typeddict-item]
    if data.get("previewStatus") is not None:
        import capo_apiportal.types.preview_status

        out["preview_status"] = capo_apiportal.types.preview_status.deserialize_json(
            data["previewStatus"]
        )
    else:
        import typing

        out["preview_status"] = typing.cast(
            "capo_apiportal.types.preview_status.PreviewStatus", ""
        )
    if data.get("statusException") is not None:
        import capo_apiportal.types.portal_status_exception

        out["status_exception"] = (
            capo_apiportal.types.portal_status_exception.deserialize_json(
                data["statusException"]
            )
        )
    if data.get("previewUrl") is not None:
        out["preview_url"] = data["previewUrl"]
    return out
