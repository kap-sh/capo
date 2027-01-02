"""Generated from Smithy shape ``com.amazonaws.quicksight#TableFieldURLConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.table_field_image_configuration
    import capo_quicksight.types.table_field_link_configuration


class TableFieldURLConfiguration(TypedDict, closed=True):
    link_configuration: NotRequired[
        "capo_quicksight.types.table_field_link_configuration.TableFieldLinkConfiguration"
    ]
    """<p>The link configuration of a table field URL.</p>"""
    image_configuration: NotRequired[
        "capo_quicksight.types.table_field_image_configuration.TableFieldImageConfiguration"
    ]
    """<p>The image configuration of a table field URL.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TableFieldURLConfiguration) -> dict:
    out: dict = {}
    if "link_configuration" in value:
        import capo_quicksight.types.table_field_link_configuration

        out["LinkConfiguration"] = (
            capo_quicksight.types.table_field_link_configuration._serialize_json(
                value["link_configuration"]
            )
        )
    if "image_configuration" in value:
        import capo_quicksight.types.table_field_image_configuration

        out["ImageConfiguration"] = (
            capo_quicksight.types.table_field_image_configuration._serialize_json(
                value["image_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> TableFieldURLConfiguration:
    out: TableFieldURLConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("LinkConfiguration") is not None:
        import capo_quicksight.types.table_field_link_configuration

        out["link_configuration"] = (
            capo_quicksight.types.table_field_link_configuration._deserialize_json(
                data["LinkConfiguration"]
            )
        )
    if data.get("ImageConfiguration") is not None:
        import capo_quicksight.types.table_field_image_configuration

        out["image_configuration"] = (
            capo_quicksight.types.table_field_image_configuration._deserialize_json(
                data["ImageConfiguration"]
            )
        )
    return out
