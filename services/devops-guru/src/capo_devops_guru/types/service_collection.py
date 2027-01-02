"""Generated from Smithy shape ``com.amazonaws.devopsguru#ServiceCollection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.service_names


class ServiceCollection(TypedDict, closed=True):
    service_names: NotRequired["capo_devops_guru.types.service_names.ServiceNames"]
    """<p>An array of strings that each specifies the name of an Amazon Web Services service.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceCollection) -> dict:
    out: dict = {}
    if "service_names" in value:
        import capo_devops_guru.types.service_names

        out["ServiceNames"] = capo_devops_guru.types.service_names._serialize_json(
            value["service_names"]
        )
    return out


def _deserialize_json(data: dict) -> ServiceCollection:
    out: ServiceCollection = {}  # type: ignore[typeddict-item]
    if data.get("ServiceNames") is not None:
        import capo_devops_guru.types.service_names

        out["service_names"] = capo_devops_guru.types.service_names._deserialize_json(
            data["ServiceNames"]
        )
    return out
