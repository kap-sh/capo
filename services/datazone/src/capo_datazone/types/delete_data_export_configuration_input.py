"""Generated from Smithy shape ``com.amazonaws.datazone#DeleteDataExportConfigurationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id


class DeleteDataExportConfigurationInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The domain ID for which you want to delete the data export configuration.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDataExportConfigurationInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDataExportConfigurationInput:
    out: DeleteDataExportConfigurationInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    return out
