"""Generated from Smithy shape ``com.amazonaws.endusermessaging#CreateBrandProfileAttributesOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.brand_profile_attribute_output_list


class CreateBrandProfileAttributesOutput(TypedDict, closed=True):
    attributes: "capo_endusermessaging.types.brand_profile_attribute_output_list.BrandProfileAttributeOutputList"
    """<p>The brand profile attributes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateBrandProfileAttributesOutput:
    out: CreateBrandProfileAttributesOutput = {}  # type: ignore[typeddict-item]
    if data.get("attributes") is not None:
        import capo_endusermessaging.types.brand_profile_attribute_output_list

        out["attributes"] = (
            capo_endusermessaging.types.brand_profile_attribute_output_list._deserialize_json(
                data["attributes"]
            )
        )
    else:
        out["attributes"] = []
    return out


def _redact_sensitive(value: CreateBrandProfileAttributesOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attributes" in value:
        import capo_endusermessaging.types.brand_profile_attribute_output_list

        out["attributes"] = (
            capo_endusermessaging.types.brand_profile_attribute_output_list._redact_sensitive(
                value["attributes"]
            )
        )
    return out
