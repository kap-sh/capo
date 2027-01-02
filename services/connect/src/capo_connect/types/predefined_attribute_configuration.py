"""Generated from Smithy shape ``com.amazonaws.connect#PredefinedAttributeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.enable_value_validation_on_association
    import capo_connect.types.is_read_only


class PredefinedAttributeConfiguration(TypedDict, closed=True):
    enable_value_validation_on_association: "capo_connect.types.enable_value_validation_on_association.EnableValueValidationOnAssociation"
    """<p>When this parameter is set to true, Connect Customer enforces strict validation on the specific values, if the values are predefined in attributes. The contact will store only valid and predefined values for teh predefined attribute key.</p>"""
    is_read_only: "capo_connect.types.is_read_only.IsReadOnly"
    """<p>A boolean flag used to indicate whether a predefined attribute should be displayed in the Connect Customer admin website.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PredefinedAttributeConfiguration:
    out: PredefinedAttributeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EnableValueValidationOnAssociation") is not None:
        out["enable_value_validation_on_association"] = data[
            "EnableValueValidationOnAssociation"
        ]
    else:
        out["enable_value_validation_on_association"] = False
    if data.get("IsReadOnly") is not None:
        out["is_read_only"] = data["IsReadOnly"]
    else:
        out["is_read_only"] = False
    return out
